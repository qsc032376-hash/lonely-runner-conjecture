// Verify local pinned upstream Lean source byte integrity.
import {readFileSync} from "node:fs";
import {join} from "node:path";
import {createHash} from "node:crypto";
const root=process.argv[2];const manifest=readFileSync(join(root,"lean/LEAN_SHA256SUMS.txt"),"utf8");
const rows=manifest.trim().split(/\r?\n/).map(l=>{const [expected,path]=l.trim().split(/\s+/);const b=readFileSync(join(root,"lean",path));const actual=createHash("sha256").update(b).digest("hex");return {path,expected,actual,bytes:b.length,match:actual===expected};});
console.log(JSON.stringify({rows,matched:rows.filter(r=>r.match).length},null,2));if(rows.some(r=>!r.match))process.exitCode=1;
