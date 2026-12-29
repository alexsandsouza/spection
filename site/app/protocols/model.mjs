// Pure helpers shared by the studio and deterministic tests.
export const phases = {
  product: {en:"Discovery & product",pt:"Descoberta e produto",es:"Descubrimiento y producto"},
  design: {en:"Design & architecture",pt:"Design e arquitetura",es:"Diseño y arquitectura"},
  governance: {en:"Governance & planning",pt:"Governança e planejamento",es:"Gobernanza y planificación"},
  build: {en:"Implementation",pt:"Implementação",es:"Implementación"},
  quality: {en:"Quality & security",pt:"Qualidade e segurança",es:"Calidad y seguridad"},
  release: {en:"Release",pt:"Entrega",es:"Entrega"},
  operate: {en:"Operations & evolution",pt:"Operação e evolução",es:"Operación y evolución"}
};
export function filterProtocols(catalog, lang, phase, query){
  const term=query.normalize("NFD").replace(/\p{Diacritic}/gu,"").toLowerCase().trim();
  return catalog.filter(p=>(phase==="all"||p.phase===phase)&&
    [p.id,p.code,p.title[lang],p.task[lang],p.inputs,p.output].join(" ").normalize("NFD").replace(/\p{Diacritic}/gu,"").toLowerCase().includes(term));
}
export function renderPrompt(p,r,lang,context){
  const safeContext=context.trim()||"[PROJECT / TASK / PROBLEM]";
  return [
    "# SPECTION "+p.id+" · "+p.title[lang],r.role,
    "## "+r.context,safeContext,"## "+r.inputs,p.inputs+"; AGENTS.md (if present).",
    "## "+r.task,p.task[lang],"## Rules / Regras / Reglas",r.rules,r[p.mode],
    "## "+r.output,p.output,r.finish
  ].join("\n\n")+"\n";
}
export function gateSummary(gates){
  return gates.reduce((s,g)=>{if(g.status==="pass"&&g.evidence.trim())s.evidenced++;else if(g.status==="blocked")s.blocked++;else s.pending++;return s;},{evidenced:0,blocked:0,pending:0});
}
