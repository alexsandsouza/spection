"use client";
import {useEffect,useState} from "react";
import catalog from "../../../kit/protocols/catalog.json";
import rules from "../../../kit/protocols/rules.json";
import {filterProtocols,renderPrompt,gateSummary,phases,type Lang,type Gate} from "./model.mjs";
import "./protocols.css";

const base=process.env.NEXT_PUBLIC_BASE_PATH||"";
const gateNames=[
  ["Business ready","Negócio validado","Negocio validado"],
  ["Specification ready","Especificação validada","Especificación validada"],
  ["Architecture ready","Arquitetura validada","Arquitectura validada"],
  ["Development ready","Desenvolvimento preparado","Desarrollo preparado"],
  ["Quality ready","Qualidade validada","Calidad validada"],
  ["Production ready","Produção preparada","Producción preparada"]
];
const gateConditions=[
  ["Problem and MVP accepted","Problema e MVP aceitos","Problema y MVP aceptados"],
  ["Testable requirements and open decisions reviewed","Requisitos testáveis e decisões revisadas","Requisitos verificables y decisiones revisadas"],
  ["Design, contracts, data and risks reviewed","Design, contratos, dados e riscos revisados","Diseño, contratos, datos y riesgos revisados"],
  ["Bounded tasks, dependencies and acceptance defined","Tarefas, dependências e aceitação definidas","Tareas, dependencias y aceptación definidas"],
  ["Actual tests, security and regression evidence","Evidências reais de testes, segurança e regressão","Evidencia real de pruebas, seguridad y regresión"],
  ["Release evidence, rollback, recovery and human approval","Evidência de entrega, rollback, recuperação e aprovação humana","Evidencia de entrega, reversión, recuperación y aprobación humana"]
];
function downloadFile(filename:string,content:string){
  const url=URL.createObjectURL(new Blob([content],{type:"text/markdown;charset=utf-8"}));
  const a=document.createElement("a");a.href=url;a.download=filename;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
}
export default function ProtocolStudio(){
  const [lang,setLang]=useState<Lang>("pt");
  const [light,setLight]=useState(false);
  const [phase,setPhase]=useState("all");
  const [query,setQuery]=useState("");
  const [selected,setSelected]=useState("21");
  const [context,setContext]=useState("");
  const [notice,setNotice]=useState("");
  const [gates,setGates]=useState<Gate[]>(()=>gateNames.map(()=>({status:"pending",evidence:""})));
  useEffect(()=>{try{const l=localStorage.getItem("spection-language");if(l==="en"||l==="pt"||l==="es")setLang(l);setLight(localStorage.getItem("spection-theme")==="light")}catch{}},[]);
  useEffect(()=>{document.documentElement.lang=lang==="pt"?"pt-BR":lang},[lang]);
  const tr=(en:string,pt:string,es:string)=>lang==="en"?en:lang==="pt"?pt:es;
  const index=lang==="en"?0:lang==="pt"?1:2;
  const filtered=filterProtocols(catalog,lang,phase,query);
  const current=filtered.find(p=>p.id===selected)||filtered[0];
  const prompt=current?renderPrompt(current,rules[lang],lang,context):"";
  const summary=gateSummary(gates);
  const setGate=(i:number,patch:Partial<Gate>)=>setGates(old=>old.map((g,j)=>i===j?{...g,...patch}:g));
  const report=()=> "# SPECTION — "+tr("Quality gate working record","Registro de portões de qualidade","Registro de controles de calidad")+"\n\n"+tr("Self-reported, not independently verified. Not a launch approval.","Autodeclarado, sem verificação independente. Não é aprovação de produção.","Autodeclarado, sin verificación independiente. No es aprobación de producción.")+"\n\n"+gates.map((g,i)=>"## "+gateNames[i][index]+"\n"+g.status+"\n"+(g.evidence.trim()||"—")).join("\n\n");
  return <main className="protocol-shell" data-theme={light?"light":"dark"}>
    <header><a className="brand" href={base+"/"}><img className="brand-logo" src={base+"/logo.svg"} alt="" width={48} height={48}/>SPECTION</a><nav><a href={base+"/builder/"}>Project Builder</a><a href={base+"/dashboard/"}>{tr("Dashboard","Painel","Panel")}</a><a href="https://github.com/alexsandsouza/spection/blob/main/docs/development-protocol.md">{tr("Guide","Guia","Guía")}</a><select aria-label={tr("Language","Idioma","Idioma")} value={lang} onChange={e=>{setLang(e.target.value as Lang);setNotice("")}}><option value="pt">Português</option><option value="en">English</option><option value="es">Español</option></select><button onClick={()=>setLight(!light)}>{light?tr("Dark","Escuro","Oscuro"):tr("Light","Claro","Claro")}</button></nav></header>
    <section className="protocol-intro"><p className="eyebrow">AI DEVELOPMENT PROTOCOL</p><h1>Prompt Studio</h1><p>{tr("30 reusable engineering protocols, from discovery to operations. Choose only what your change needs.","30 protocolos reutilizáveis de engenharia, da descoberta à operação. Escolha apenas os necessários para sua mudança.","30 protocolos reutilizables de ingeniería, del descubrimiento a la operación. Elige solo los necesarios para tu cambio.")}</p><div className="protocol-actions"><a className="secondary" href={base+"/builder/"}>{tr("Create project","Criar projeto","Crear proyecto")}</a><button onClick={()=>downloadFile("SPECTION-PROTOCOLS.md",catalog.map(p=>renderPrompt(p,rules[lang],lang,"")).join("\n---\n\n"))}>{tr("Export all 30 prompts","Exportar os 30 prompts","Exportar los 30 prompts")}</button></div></section>
    <div className="protocol-grid">
      <aside className="protocol-panel">
        <label htmlFor="protocol-search">{tr("Find a protocol","Buscar protocolo","Buscar protocolo")}</label><input id="protocol-search" value={query} onChange={e=>{setQuery(e.target.value);setNotice("")}} placeholder={tr("Search name, ID or task","Nome, ID ou tarefa","Nombre, ID o tarea")}/>
        <label htmlFor="protocol-phase">{tr("Lifecycle phase","Fase do ciclo de vida","Fase del ciclo de vida")}</label><select id="protocol-phase" value={phase} onChange={e=>{setPhase(e.target.value);setNotice("")}}><option value="all">{tr("All phases","Todas as fases","Todas las fases")}</option>{Object.entries(phases).map(([k,v])=><option value={k} key={k}>{v[lang]}</option>)}</select>
        <p role="status">{filtered.length} / {catalog.length}</p>
        <div className="protocol-results">{filtered.map(p=><button key={p.id} aria-pressed={current?.id===p.id} onClick={()=>{setSelected(p.id);setNotice("")}}><small>{p.id} · {p.code}</small><strong>{p.title[lang]}</strong></button>)}</div>
        {!filtered.length&&<p>{tr("No matching protocols.","Nenhum protocolo encontrado.","No hay protocolos.")}</p>}
      </aside>
      <section className="protocol-panel protocol-detail">
        {current?<><span className="eyebrow">{phases[current.phase][lang]} · {current.id}</span><h2>{current.title[lang]}</h2><p>{current.task[lang]}</p><dl><dt>{tr("Sources","Fontes","Fuentes")}</dt><dd>{current.inputs}</dd><dt>{tr("Artifact / evidence","Artefato / evidência","Artefacto / evidencia")}</dt><dd>{current.output}</dd></dl>
        <label htmlFor="protocol-context">{tr("Project / task context (optional)","Contexto do projeto / tarefa (opcional)","Contexto del proyecto / tarea (opcional)")}</label><textarea id="protocol-context" rows={4} value={context} onChange={e=>{setContext(e.target.value);setNotice("")}} placeholder={tr("Describe the approved scope; do not enter secrets.","Descreva o escopo aprovado; não informe segredos.","Describe el alcance aprobado; no introduzcas secretos.")}/><small>{tr("Context stays in this session; nothing is sent to an AI service.","O contexto fica nesta sessão; nada é enviado a serviços de IA.","El contexto queda en esta sesión; no se envía a servicios de IA.")}</small>
        <div className="protocol-actions"><button className="primary" onClick={async()=>{try{await navigator.clipboard.writeText(prompt);setNotice(tr("Copied","Copiado","Copiado"))}catch{setNotice(tr("Clipboard unavailable. Select or download the prompt.","Área de transferência indisponível. Selecione ou baixe o prompt.","Portapapeles no disponible. Selecciona o descarga el prompt."))}}}>{tr("Copy prompt","Copiar prompt","Copiar prompt")}</button><button onClick={()=>downloadFile("SPECTION-"+current.id+"-"+current.code+".md",prompt)}>{tr("Download Markdown","Baixar Markdown","Descargar Markdown")}</button></div>
        <p role="status" className="protocol-status">{notice}</p><pre tabIndex={0}>{prompt}</pre></>:<p>{tr("Select a protocol to view its instructions.","Selecione um protocolo para ver suas instruções.","Selecciona un protocolo para ver instrucciones.")}</p>}
      </section>
    </div>
    <section className="protocol-gates"><h2>Quality Gates</h2><p>{tr("Manual working record; apply gates proportionally to risk. Evidence links and responsible human review are required; the studio never authorizes release.","Registro manual de trabalho; aplique portões proporcionalmente ao risco. Evidências e revisão humana são necessárias; o Studio nunca autoriza uma entrega.","Registro manual; aplica controles proporcionalmente al riesgo. Se requieren evidencias y revisión humana; Studio nunca autoriza una entrega.")}</p>
    <p role="status">{summary.evidenced}/6 {tr("reported with evidence","declarados com evidência","declarados con evidencia")} · {summary.blocked} {tr("blocked","bloqueados","bloqueados")} · {summary.pending} {tr("pending","pendentes","pendientes")}</p>
    <div className="gate-grid">{gates.map((g,i)=><article className="protocol-panel" key={i}><h3>{gateNames[i][index]}</h3><p>{gateConditions[i][index]}</p><label htmlFor={"gate-state-"+i}>{tr("Status","Status","Estado")}</label><select id={"gate-state-"+i} value={g.status} onChange={e=>setGate(i,{status:e.target.value})}><option value="pending">{tr("Pending","Pendente","Pendiente")}</option><option value="pass">{tr("Reported pass","Aprovado declarado","Aprobado declarado")}</option><option value="warning">{tr("Warning / review","Alerta / revisão","Alerta / revisión")}</option><option value="na">{tr("Not applicable (justify)","Não se aplica (justificar)","No aplica (justificar)")}</option><option value="blocked">{tr("Blocked","Bloqueado","Bloqueado")}</option></select><label htmlFor={"gate-evidence-"+i}>{tr("Evidence / link / reviewer / reason","Evidência / link / revisor / motivo","Evidencia / enlace / revisor / motivo")}</label><textarea id={"gate-evidence-"+i} rows={2} value={g.evidence} onChange={e=>setGate(i,{evidence:e.target.value})}/>{(g.status==="pass"||g.status==="na")&&!g.evidence.trim()&&<small>{tr("Evidence required; still pending.","Evidência necessária; ainda pendente.","Evidencia requerida; aún pendiente.")}</small>}</article>)}</div>
    <button onClick={()=>downloadFile("SPECTION-GATES.md",report())}>{tr("Export gate record","Exportar registro dos portões","Exportar registro de controles")}</button></section>
  </main>
}
