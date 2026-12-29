// Tira as telas do site no emulador Android (3 idiomas x 2 temas), com dados inventados, e grava site/img/telas/<idioma>/<tema>/*.webp.
// Precisa de: emulador ligado, o APK de DEPURAÇÃO do Nicska instalado (a WebView só se deixa dirigir assim), adb e ffmpeg.
// Uso: node tools/capturar.mjs
import { execFileSync } from "node:child_process";
import { mkdirSync, rmSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const APP = "app.nicska";
const SAIDA = new URL("../site/img/telas/", import.meta.url).pathname;
const IDIOMAS = { pt: "pt-BR", en: "en-US", es: "es-419" };
const TEMAS = { escuro: "yes", claro: "no" };
const adb = (...a) => execFileSync("adb", a, { maxBuffer: 64e6 });
const shell = (c) => adb("shell", c).toString();
const espera = (ms) => new Promise((r) => setTimeout(r, ms));
const demo = (c) => shell(`am broadcast -a com.android.systemui.demo -e command ${c}`);

/** A conexão aberta com a WebView (só uma por vez). */
let conexao = null;

function fechar() {
  conexao?.close();
  conexao = null;
}

/** A página da WebView do app, esperando até 30 s ela aparecer. */
async function acharPagina() {
  for (let i = 0; i < 30; i++) {
    await espera(1000);
    const socket = shell("cat /proc/net/unix").match(/webview_devtools_remote_\d+/)?.[0];
    if (!socket) continue;
    adb("forward", "tcp:9555", `localabstract:${socket}`);
    const paginas = await fetch("http://127.0.0.1:9555/json").then((r) => r.json()).catch(() => []);
    if (paginas[0]?.webSocketDebuggerUrl) return paginas[0].webSocketDebuggerUrl;
  }
  throw new Error("a WebView não apareceu em 30 s: o APK instalado é o de depuração?");
}

/** Abre o app e liga no depurador da WebView; devolve `av(expressão)`. */
async function abrir() {
  fechar();
  shell(`am force-stop ${APP}`);
  shell(`am start -n ${APP}/.MainActivity`);
  const ws = (conexao = new WebSocket(await acharPagina()));
  await new Promise((ok, erro) => { ws.onopen = ok; ws.onerror = () => erro(new Error("o depurador da WebView recusou a conexão")); });
  await espera(3000); // a primeira tela termina de desenhar
  let n = 0;
  const esperando = new Map();
  ws.onmessage = (e) => { const m = JSON.parse(e.data); esperando.get(m.id)?.ok(m); };
  ws.onclose = () => { for (const p of esperando.values()) p.erro(new Error("a conexão com a WebView caiu")); };
  return async (expression) => {
    const m = await new Promise((ok, erro) => { esperando.set(++n, { ok, erro }); ws.send(JSON.stringify({ id: n, method: "Runtime.evaluate", params: { expression, awaitPromise: true, returnByValue: true } })); });
    esperando.delete(m.id);
    if (m.result.exceptionDetails) throw new Error(`${expression}: ${JSON.stringify(m.result.exceptionDetails)}`);
    return m.result.result.value;
  };
}

/** Um percurso com meta e quatro sessões de tentativas que vão melhorando (tudo inventado). */
function dados() {
  const DIA = 86400000, agora = Date.now();
  const percurso = { id: "bill-demo", nome: "Bill Drill", disparos_minimos: 6, meta_tempo_ms: 2900, criado_em: agora - 60 * DIA };
  const sessoes = [[24, [3900, 3720, 3810]], [17, [3550, 3420, 3600]], [10, [3210, 3300, 3080]], [3, [2990, 2840, 3060, 2870]]];
  const tentativas = sessoes.flatMap(([dias, totais], s) => totais.map((total, i) => {
    const quando = agora - dias * DIA + i * 120000, primeiro = Math.round(total * 0.42), split = (total - primeiro) / 5;
    const disparos = [0, 1, 2, 3, 4, 5].map((k) => Math.round(primeiro + k * split + [0, -18, 22, -9, 31, 0][k]));
    return { id: `t${s}-${i}`, percurso_id: percurso.id, data: new Date(quando - 3 * 3600000).toISOString().replace("Z", "-03:00"), quando, atraso_ms: 2300, inicio: "detectado", disparos_ms: disparos, editada: { apagados: 0, inseridos: 0 }, detector: { versao: 1, sensibilidade: 0.5, tempo_morto_ms: 80 } };
  }));
  return { percurso, tentativas };
}

async function semear(av) {
  const { percurso, tentativas } = dados();
  await av(`new Promise((ok, erro) => { const p = indexedDB.open("nk-dados"); p.onerror = () => erro(p.error); p.onsuccess = () => { const t = p.result.transaction(["percursos", "tentativas"], "readwrite");
    t.objectStore("percursos").put(${JSON.stringify(percurso)}); for (const x of ${JSON.stringify(tentativas)}) t.objectStore("tentativas").put(x); t.oncomplete = () => ok(true); }; })`);
}

/** Percorre as telas; `foto(nome)` fotografa a que está aberta. */
async function percorrer(av, foto) {
  const toca = async (js) => { await av(js); await espera(900); };
  const cartao = (i) => `document.querySelectorAll('details.cartao summary')[${i}]`;
  await foto("cronometro");
  await toca(`${cartao(0)}.click()`);
  await foto("opcoes");
  await toca(`${cartao(0)}.click(); ${cartao(1)}.click()`);
  await foto("par-time");
  await toca(`${cartao(1)}.click(); document.querySelectorAll('[role=tab]')[1].click()`);
  await toca(`document.querySelector('.historico .percurso').click()`);
  await foto("evolucao");
  await toca(`document.querySelector('#hist-aba-tentativas').click()`);
  await toca(`document.querySelector('.tentativas li details summary')?.click()`);
  await foto("tentativas");
  await toca(`document.querySelector('#hist-aba-analises').click()`);
  await foto("splits");
  await toca(`document.querySelector('#hist-aba-comparar').click()`);
  await foto("comparar");
  // Os Ajustes partem do app reaberto, e só são fotografados se a página é mesmo a deles.
  const novo = await abrir();
  await novo(`document.querySelector('a[href="/ajustes"]').click()`);
  await espera(4000);
  const onde = await novo("location.pathname");
  if (onde !== "/ajustes") throw new Error(`não abriu os Ajustes (está em ${onde})`);
  await foto("ajustes");
}

const temp = join(tmpdir(), "nk-tela.png");
shell("wm size 1080x1920");
shell("settings put global sysui_demo_allowed 1");
for (const c of ["enter", "clock -e hhmm 0941", "battery -e level 100 -e plugged false", "network -e wifi show -e level 4 -e fully true", "network -e mobile hide", "notifications -e visible false"]) demo(c);
try {
  shell(`pm clear ${APP}`);
  shell(`pm grant ${APP} android.permission.POST_NOTIFICATIONS`);
  const primeira = await abrir();
  await semear(primeira);
  // O aviso "aplicativo independente" aparece uma vez no topo dos Ajustes: aceita agora para não entrar na foto.
  await primeira(`document.querySelector('a[href="/ajustes"]').click()`);
  await espera(3000);
  await primeira(`document.querySelector('.aviso button')?.click()`);
  await espera(1000);
  // Idem o "pouca memória" do emulador: o último botão é o "Agora não".
  await primeira(`[...document.querySelectorAll('.aviso button')].at(-1)?.click()`);
  await espera(1000);
  for (const [idioma, etiqueta] of Object.entries(IDIOMAS)) {
    for (const [tema, noite] of Object.entries(TEMAS)) {
      shell(`cmd locale set-app-locales ${APP} --locales ${etiqueta}`);
      shell(`cmd uimode night ${noite}`);
      const pasta = join(SAIDA, idioma, tema);
      mkdirSync(pasta, { recursive: true });
      await percorrer(await abrir(), async (nome) => {
        await espera(1200);
        writeFileSync(temp, adb("exec-out", "screencap", "-p"));
        execFileSync("ffmpeg", ["-v", "error", "-y", "-i", temp, "-vf", "scale=720:1280:flags=lanczos", "-quality", "86", join(pasta, `${nome}.webp`)]);
      });
      console.log(idioma, tema, "ok");
    }
  }
} finally {
  fechar();
  try { adb("forward", "--remove", "tcp:9555"); } catch { /* não chegou a ser criado */ }
  demo("exit");
  shell("wm size reset");
  shell("cmd uimode night auto");
  rmSync(temp, { force: true });
}
process.exit(0);
