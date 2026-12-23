"use strict";
/* Explorador da base — roda no navegador sobre docs/data/snapshot.json.
   Só itens confirmados aparecem como fato. Sem innerHTML com dado da base:
   tudo via textContent/createElement. */
const FERRAMENTAS = [
  ["eca_buscar_requisito", "Busca requisito/orientação na base, com fonte e data por item."],
  ["eca_checklist_servico", "Checklist de adequação por tipo de serviço (loja de apps, rede social, lootbox…)."],
  ["eca_prazos", "Adaptação até 17/03/2027; fiscalização a partir de 18/03/2027, com contagem de dias."],
  ["eca_metodos_afericao", "Verificação, estimativa e inferência — riscos e mitigações por método."],
  ["eca_niveis_risco", "Baixo, moderado e alto risco: quando aferir e com que confiabilidade."],
  ["eca_requisitos_gerais", "Os seis requisitos gerais: proporcionalidade, acurácia, privacidade, inclusão, transparência, interoperabilidade."],
  ["eca_cadeia_responsabilidade", "Dois níveis de responsabilidade e o sinal de idade."],
  ["eca_base_info", "Versão, fontes, diff e itens a_verificar (rotulados, não são fato)."],
];
const CHECKLISTS = {
  loja_apps_sistema_operacional: ["cadeia-dois-niveis","sinal-de-idade","divergencia-menor-idade","req-interoperabilidade","req-privacidade","req-transparencia-auditabilidade","prazo-adaptacao-2027-03-17"],
  rede_social: ["segundo-nivel-responsabilidade","redes-sociais-16-18","publicidade-perfilamento","risco-moderado","afericao-em-camadas","divergencia-menor-idade","req-transparencia-auditabilidade","prazo-adaptacao-2027-03-17"],
  jogo_eletronico: ["risco-moderado","segundo-nivel-responsabilidade","afericao-em-camadas","req-inclusao","req-privacidade","prazo-adaptacao-2027-03-17"],
  jogo_com_lootbox: ["risco-alto","metodo-verificacao","autodeclaracao-insuficiente","estimativa-como-verificacao","req-acuracia-robustez","req-privacidade","fiscalizacao-2027-03-18"],
  comercio_eletronico: ["risco-moderado","segundo-nivel-responsabilidade","sinal-de-idade","req-proporcionalidade","req-privacidade","prazo-adaptacao-2027-03-17"],
  produto_ou_conteudo_proibido_menores: ["risco-alto","metodo-verificacao","autodeclaracao-insuficiente","documento-numero-insuficiente","estimativa-como-verificacao","inferencia-so-complementar","req-acuracia-robustez","req-privacidade","fiscalizacao-2027-03-18"],
  servico_geral_baixo_risco: ["risco-baixo","req-proporcionalidade","idade-nao-identidade","avaliacao-risco-dimensoes"],
};
let base = null;

function el(tag, texto, classe) {
  const n = document.createElement(tag);
  if (classe) n.className = classe;
  if (texto != null) n.textContent = texto;
  return n;
}
function norm(s) {
  return s.toLowerCase().normalize("NFKD").replace(/[̀-ͯ]/g, "");
}
function confirmados() {
  return base.registros.filter((r) => r.status === "confirmada");
}
function mostrar(itens, vazio) {
  const box = document.getElementById("resultado");
  box.replaceChildren();
  if (!itens.length) {
    box.appendChild(el("p", vazio, "dica"));
    return;
  }
  for (const r of itens) {
    const card = el("article", null, "item");
    card.appendChild(el("h4", r.titulo));
    card.appendChild(el("p", r.resumo));
    const fonte = el("p", null, "fonte");
    fonte.appendChild(document.createTextNode("Fonte: " + r.fonte_nome + " · " + r.fonte_data + " · base " + r.versao + " · "));
    const a = el("a", "abrir fonte");
    a.href = typeof r.fonte_url === "string" && r.fonte_url.startsWith("https://") ? r.fonte_url : "#";
    a.rel = "noopener noreferrer";
    fonte.appendChild(a);
    card.appendChild(fonte);
    box.appendChild(card);
  }
}
function buscar() {
  const termo = norm(document.getElementById("busca").value.trim());
  if (!termo || !base) return;
  const achados = confirmados().filter((r) =>
    norm(r.titulo + " " + r.resumo + " " + (r.temas || []).join(" ")).includes(termo)
  );
  mostrar(achados.slice(0, 10), "Nada confirmado para esse termo na base atual.");
}
function checklist() {
  if (!base) return;
  const tipo = document.getElementById("tipo-servico").value;
  const porId = new Map(confirmados().map((r) => [r.id, r]));
  mostrar((CHECKLISTS[tipo] || []).map((id) => porId.get(id)).filter(Boolean), "Checklist vazio.");
}
function prazos() {
  if (!base) return;
  mostrar(confirmados().filter((r) => r.categoria === "prazo"), "Sem prazos na base.");
}
function ativarAba(nome) {
  for (const n of ["busca", "checklist", "prazos"]) {
    document.getElementById("aba-" + n).classList.toggle("ativa", n === nome);
    document.getElementById("aba-" + n).setAttribute("aria-selected", n === nome ? "true" : "false");
    document.getElementById("painel-" + n).classList.toggle("oculto", n !== nome);
  }
}
async function iniciar() {
  const grade = document.getElementById("grade-ferramentas");
  // Cartoes ja vem pre-renderizados no HTML (CLS, AUD-04): so montar
  // se a grade estiver vazia, sem duplicar nem deslocar.
  for (const [nome, desc] of grade.children.length ? [] : FERRAMENTAS) {
    const card = el("div", null, "cartao-tool");
    card.appendChild(el("code", nome));
    card.appendChild(el("p", desc));
    grade.appendChild(card);
  }
  for (const n of ["busca", "checklist", "prazos"]) {
    document.getElementById("aba-" + n).addEventListener("click", () => ativarAba(n));
  }
  document.getElementById("btn-busca").addEventListener("click", buscar);
  document.getElementById("busca").addEventListener("input", buscar);
  document.getElementById("btn-checklist").addEventListener("click", checklist);
  document.getElementById("btn-prazos").addEventListener("click", prazos);
  try {
    const resp = await fetch("data/snapshot.json");
    if (!resp.ok) throw new Error("snapshot indisponível");
    base = await resp.json();
  } catch {
    // Sem rejeição não tratada no console (A39, auditoria 13/12).
    // Estado de erro (A95) com recuperação: recarregar a página.
    const carregandoErro = document.getElementById("estado-carregando");
    if (carregandoErro) carregandoErro.remove();
    const erro = el("div", null, "estado-erro");
    erro.setAttribute("role", "alert");
    erro.appendChild(el("p", "Base de dados indisponível no momento."));
    const btn = el("button", "Recarregar a página", "botao botao-indigo");
    btn.type = "button";
    btn.addEventListener("click", () => window.location.reload());
    erro.appendChild(btn);
    document.querySelector("main").prepend(erro);
    return;
  }
  const carregando = document.getElementById("estado-carregando");
  if (carregando) carregando.remove();
  document.getElementById("num-confirmados").textContent = String(confirmados().length);
  document.getElementById("num-versao").textContent = base.versao;
  document.getElementById("rodape-versao").textContent = base.versao;
  const dias = Math.ceil((new Date("2027-03-17T23:59:59-03:00") - new Date()) / 86400000);
  document.getElementById("num-dias").textContent = dias >= 0 ? String(dias) : "vencido";
  document.getElementById("busca").value = "lootbox";
  buscar();
}
iniciar();
