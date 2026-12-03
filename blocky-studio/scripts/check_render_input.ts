// Pre-flight check for the render input: validates projects/<name>/final.json against the SAME schema the
// render uses, BEFORE an expensive render starts. A schema mismatch here is the classic cause of a
// "ZodError at src/engine/programs/reel.ts" one hour into a CI render.
//   npx tsx scripts/check_render_input.ts projects/<name>
import fs from "node:fs";
import path from "node:path";
import { shotsFile } from "../src/schema/shots";
import { castFile } from "../src/schema/cast";

const dir = process.argv[2];
if (!dir) { console.error("usage: npx tsx scripts/check_render_input.ts projects/<name>"); process.exit(1); }
const file = path.join(dir, "final.json");
if (!fs.existsSync(file)) {
  console.error(`FAIL ${file} does not exist. Build it first: npx tsx scripts/build-video.ts ${dir}`);
  process.exit(1);
}
const json = JSON.parse(fs.readFileSync(file, "utf8"));
const show = (e: { issues: { path: (string | number)[]; message: string }[] }) => {
  for (const i of e.issues.slice(0, 12)) console.log(`  - [${i.path.join(".")}] ${i.message}`);
};

let ok = true;

// The composition passes final.json's "shots" object to the engine. Validate exactly that.
try {
  shotsFile.parse(json.shots);
  console.log("ok  shots object matches the schema (this is what the render parses)");
} catch (e: any) {
  ok = false;
  console.log(`FAIL the "shots" object in ${file} does not match the current schema:`);
  show(e);
  console.log("  most likely the file was built before a schema update. Rebuild it:");
  console.log(`    npx tsx scripts/build-video.ts ${dir}`);
}

// Known wiring mistake: the WHOLE final.json reaching the engine (captions/audio are not part of the schema).
try {
  shotsFile.parse(json);
  console.log("note  the whole file also parses (it has no captions/audio keys)");
} catch {
  console.log("ok  captions/audio stay outside the schema - make sure the Final composition passes only props.shots to CanvasHost");
}

// cast is validated with the render's rules too; a cast error surfaces at the same parse call.
const cast = json.shots?.cast;
if (cast) {
  try {
    castFile.parse(cast);
    console.log("ok  cast embedded in final.json matches the cast schema");
  } catch (e: any) {
    ok = false;
    console.log("FAIL the cast inside final.json does not match the current cast schema:");
    show(e);
    console.log("  rebuild final.json (npx tsx scripts/build-video.ts " + dir + ") or update projects cast.json");
  }
}

console.log(ok ? "RESULT: render input is valid - safe to render" : "RESULT: fix the issues above before rendering (a CI render would fail on frame 1)");
process.exit(ok ? 0 : 1);
