import test from "node:test";
import assert from "node:assert/strict";
import {readFileSync} from "node:fs";
import {filterProtocols,renderPrompt,gateSummary} from "./model.mjs";
const read = name=>JSON.parse(readFileSync(new URL("../../../kit/protocols/"+name,import.meta.url),"utf8"));
const catalog=read("catalog.json"),rules=read("rules.json");
test("30 unique protocols, seven phases, three languages",()=>{
  assert.equal(catalog.length,30);
  assert.equal(new Set(catalog.map(p=>p.id)).size,30);
  assert.equal(new Set(catalog.map(p=>p.phase)).size,7);
  for(const p of catalog)for(const lang of ["pt","en","es"])assert.ok(p.title[lang]&&p.task[lang]);
});
test("accent-insensitive and phase filtering",()=>{
  assert.ok(filterProtocols(catalog,"pt","all","autenticacao").some(p=>p.id==="11"));
  assert.ok(filterProtocols(catalog,"pt","release","").every(p=>p.phase==="release"));
  assert.deepEqual(filterProtocols(catalog,"en","all","nonsense-absent"),[]);
});
test("prompt embeds guardrails and context",()=>{
  const text=renderPrompt(catalog[0],rules.pt,"pt","App acadêmico");
  assert.match(text,/App acadêmico/);
  assert.match(text,/não escreva código/);
  assert.match(text,/aprovação explícita/);
});
test("gate status cannot count pass without evidence",()=>{
  assert.deepEqual(gateSummary([{status:"pass",evidence:" "},{status:"pass",evidence:"issue #1"},{status:"blocked",evidence:""}]),{evidenced:1,blocked:1,pending:1});
});
