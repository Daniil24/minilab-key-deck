'use strict';
const api = () => window.pywebview.api;
const $ = s => document.querySelector(s);
const $$ = s => [...document.querySelectorAll(s)];
const NOTES = ["C","C#","D","D#","E","F","F#","G","G#","A","A#","B"];
const WHITE = new Set([0,2,4,5,7,9,11]);
const noteName = n => NOTES[n%12] + (Math.floor(n/12)-1);
function bindLabel(b){
  if(!b) return "";
  if(b.cc==="wheel") return "🖱 wheel";
  if(b.cc==="volume") return "🔊 vol";
  if(b.cc==="keys") return (b.up||"·").toUpperCase()+"/"+(b.down||"·").toUpperCase();
  if(b.zones) return (b.zones[0].key||"").toUpperCase()+"/"+(b.zones[b.zones.length-1].key||"").toUpperCase();
  return (b.key||"").toUpperCase();
}
const bindMode = b => (b && b.zones) ? (b.zones[0].mode||"hold") : (b?b.mode:"hold");
function ctrlName(cid){
  if(cid.startsWith("n")) return noteName(parseInt(cid.split(":")[1]));
  if(cid.startsWith("c")) return "CC "+cid.split(":")[1];
  if(cid.startsWith("pitch")) return "Pitch";
  return cid;
}

let M = {}, B = {}, S = {}, curMode = "hold", assignCid = null, armed = false;

/* pad-grid logo (mini launchpad) */
const LOGO_HUES = [0.0,0.10,0.30, 0.55,0.75,0.92, 0.15,0.45,0.65];
function hsv(h,s,v){let f=(n,k=(n+h*6)%6)=>v-v*s*Math.max(Math.min(k,4-k,1),0);
  return `rgb(${Math.round(f(5)*255)},${Math.round(f(3)*255)},${Math.round(f(1)*255)})`;}
function buildLogo(el){ if(!el) return; el.innerHTML="";
  for(let i=0;i<9;i++){const c=document.createElement("i");c.style.setProperty("--c",hsv(LOGO_HUES[i],0.95,1));el.appendChild(c);} }

/* ---------- key capture (JS keydown -> keyinject name) ---------- */
const CODEMAP = {Space:"space",Enter:"enter",Escape:"esc",Tab:"tab",Backspace:"backspace",
  ArrowUp:"up",ArrowDown:"down",ArrowLeft:"left",ArrowRight:"right",
  Minus:"-",Equal:"=",BracketLeft:"[",BracketRight:"]",Semicolon:";",Quote:"'",
  Backquote:"`",Backslash:"\\",Comma:",",Period:".",Slash:"/"};
function keyName(e){
  const c = e.code;
  if(["ShiftLeft","ShiftRight"].includes(c)) return "shift";
  if(["ControlLeft","ControlRight"].includes(c)) return "ctrl";
  if(["AltLeft","AltRight"].includes(c)) return "alt";
  if(["MetaLeft","MetaRight"].includes(c)) return "win";
  let base=null;
  if(/^Key[A-Z]$/.test(c)) base=c.slice(3).toLowerCase();
  else if(/^Digit[0-9]$/.test(c)) base=c.slice(5);
  else if(/^F([1-9]|1[0-2])$/.test(c)) base=c.toLowerCase();
  else if(CODEMAP[c]) base=CODEMAP[c];
  if(!base) return null;
  const mods=[];
  if(e.ctrlKey) mods.push("ctrl");
  if(e.shiftKey) mods.push("shift");
  if(e.altKey) mods.push("alt");
  return mods.length ? mods.join("+")+"+"+base : base;
}

/* ---------- horizontal drag/wheel scroll ---------- */
function dragScroll(el){
  if(!el || el._ds) return; el._ds=true;
  let down=false, sx=0, sl=0, moved=false;
  el.addEventListener("mousedown", e=>{ down=true; moved=false; sx=e.pageX; sl=el.scrollLeft; el.classList.add("drag"); });
  window.addEventListener("mousemove", e=>{ if(!down) return; const dx=e.pageX-sx; if(Math.abs(dx)>4) moved=true; el.scrollLeft=sl-dx; });
  window.addEventListener("mouseup", ()=>{ if(down){ down=false; el.classList.remove("drag"); if(moved){ el._suppress=true; setTimeout(()=>{el._suppress=false;},30); } } });
  el.addEventListener("click", e=>{ if(el._suppress){ e.stopPropagation(); e.preventDefault(); } }, true);
  el.addEventListener("wheel", e=>{ if(e.deltaY && !e.shiftKey){ el.scrollLeft += e.deltaY; e.preventDefault(); } }, {passive:false});
}

/* ---------- strings ---------- */
function applyStrings(){
  $$("[data-s]").forEach(el=>{ const k=el.dataset.s; if(S[k]!=null) el.textContent=S[k]; });
  $("#keyInput").placeholder = "d / space / shift+a";
}

/* ---------- build device view ---------- */
function padCid(n){ return "n9:"+n; }
function keyCid(n){ return "n0:"+n; }

function buildPads(){
  const wrap = $("#pads"); wrap.innerHTML="";
  M.pads.forEach((n,i)=>{
    const cid = padCid(n);
    const d = document.createElement("div");
    d.className="pad"; d.dataset.cid=cid;
    d.onclick = ()=>openAssign(cid);
    wrap.appendChild(d);
  });
  refreshPadLabels();
}
function refreshPadLabels(){
  $$("#pads .pad").forEach((d)=>{
    const cid=d.dataset.cid, b=B[cid];
    const label = "P"+(M.pads.indexOf(parseInt(cid.split(":")[1]))+1);
    d.classList.toggle("mapped", !!b);
    d.innerHTML = b
      ? `<div class="pk">${bindLabel(b)}</div><div class="pn">${label} · ${bindMode(b)==='tap'?'tap':'hold'}</div>`
      : `<div class="pk empty">+</div><div class="pn">${label}</div>`;
  });
}

function buildPiano(){
  const piano=$("#piano"); piano.innerHTML="";
  const notes=M.keys;
  const whites=notes.filter(n=>WHITE.has(n%12));
  const nW=whites.length, wW=100/nW;
  // white keys
  whites.forEach(n=>{
    const cid=keyCid(n);
    const el=document.createElement("div");
    el.className="wkey"; el.dataset.cid=cid;
    el.onclick=()=>openAssign(cid);
    piano.appendChild(el);
  });
  // black keys positioned over boundaries
  notes.filter(n=>!WHITE.has(n%12)).forEach(n=>{
    const cid=keyCid(n);
    const whitesBefore=whites.filter(w=>w<n).length;
    const el=document.createElement("div");
    el.className="bkey"; el.dataset.cid=cid;
    el.style.width=(wW*0.62)+"%";
    el.style.left=(whitesBefore*wW - wW*0.31)+"%";
    el.onclick=()=>openAssign(cid);
    piano.appendChild(el);
  });
  refreshKeyLabels();
  // center the view on the middle octave (C4=60) instead of the lowest key
  requestAnimationFrame(()=>{
    const wrap=$(".pianowrap"), mid=piano.querySelector('[data-cid="n0:60"]');
    if(wrap && mid) wrap.scrollLeft = mid.offsetLeft - wrap.clientWidth/2 + mid.offsetWidth/2;
  });
}
function refreshKeyLabels(){
  $$("#piano .wkey, #piano .bkey").forEach(el=>{
    const cid=el.dataset.cid, n=parseInt(cid.split(":")[1]), b=B[cid];
    el.classList.toggle("mapped", !!b);
    if(el.classList.contains("wkey"))
      el.innerHTML = `<div class="kk">${bindLabel(b)}</div><div class="kn">${noteName(n)}</div>`;
    else
      el.innerHTML = `<div class="kk">${bindLabel(b)}</div>`;
  });
}

/* ---------- bindings list ---------- */
function renderBindings(){
  const wrap=$("#bindList"); wrap.innerHTML="";
  const cids=Object.keys(B);
  if(!cids.length){ wrap.innerHTML=`<div class="bindempty">${S.no_bindings}</div>`; return; }
  cids.sort((a,b)=>{
    const pa=a.startsWith("n9")?1:0, pb=b.startsWith("n9")?1:0;
    return pa-pb || parseInt(a.split(":")[1])-parseInt(b.split(":")[1]);
  });
  cids.forEach(cid=>{
    const b=B[cid], isPad=cid.startsWith("n9"), isCont=cid.startsWith("c")||cid.startsWith("pitch");
    const nm = ctrlName(cid);
    const icon = isCont ? "🎛" : (isPad ? "🥁" : "🎹");
    const row=document.createElement("div"); row.className="brow";
    row.innerHTML=`<span class="bwhere">${icon}</span>
      <span class="bmid"><div class="bctl">${nm} <span class="bval">→ ${bindLabel(b)}</span></div>
      <div class="bmode">${b.cc?(b.cc==='keys'?'↕ '+S.cc_keys:(b.cc==='wheel'?S.cc_wheel:S.cc_volume)):(bindMode(b)==='tap'?S.tap:S.hold)+(b.zones?' · velocity':'')}</div></span>
      <span class="x" title="${S.remove}">✕</span>`;
    row.querySelector(".bctl").onclick=()=>openAssign(cid);
    row.querySelector(".x").onclick=async()=>{ await api().unbind(cid); await reloadBindings(); };
    wrap.appendChild(row);
  });
}

async function reloadBindings(){
  B = await api().bindings();
  refreshPadLabels(); refreshKeyLabels(); renderBindings();
}

/* ---------- assign modal ---------- */
function setMode(m){
  curMode=m;
  $("#modeHold").classList.toggle("on", m==="hold");
  $("#modeTap").classList.toggle("on", m==="tap");
  $("#modeHint").textContent = m==="hold" ? S.hold_hint : S.tap_hint;
}
function setVel(on){
  $("#velToggle").checked=on;
  $("#zoneBox").style.display = on ? "block" : "none";
  $("#softLbl").style.display = on ? "block" : "none";
}
let ccMode="keys";
function setCC(m){
  ccMode=m;
  $("#ccKeysBtn").classList.toggle("on", m==="keys");
  $("#ccWheelBtn").classList.toggle("on", m==="wheel");
  $("#ccVolBtn").classList.toggle("on", m==="volume");
  $("#ccKeysBox").style.display = m==="keys" ? "block":"none";
}
function openAssign(cid){
  assignCid=cid;
  $("#assignTarget").textContent = ctrlName(cid);
  const b=B[cid];
  const isCont = cid.startsWith("c") || cid.startsWith("pitch");
  $("#noteBox").style.display = isCont ? "none":"block";
  $("#contBox").style.display = isCont ? "block":"none";
  if(isCont){
    setCC((b && b.cc) || "keys");
    $("#ccUp").value = (b && b.up) || "";
    $("#ccDown").value = (b && b.down) || "";
  } else {
    const hasZones = b && b.zones && b.zones.length>=2;
    if(hasZones){
      const soft=b.zones[0], hard=b.zones[b.zones.length-1];
      $("#keyInput").value=soft.key||""; $("#capKey").textContent=(soft.key||"—").toUpperCase();
      setMode(soft.mode||"hold");
      $("#zHard").value=hard.key||"";
      $("#zThresh").value=soft.vmax||64; $("#zThreshVal").textContent=soft.vmax||64;
      setVel(true);
    } else {
      $("#keyInput").value = b ? (b.key||"") : "";
      $("#capKey").textContent = b ? (b.key||"—").toUpperCase() : "—";
      setMode(b ? b.mode : "hold");
      $("#zHard").value=""; $("#zThresh").value=64; $("#zThreshVal").textContent="64";
      setVel(false);
    }
    arm(true);
  }
  $("#assignRemove").style.display = b ? "flex" : "none";
  $("#assignOverlay").classList.add("show");
}
function arm(on){ armed=on; $("#capBox").classList.toggle("armed", on); }
function closeAssign(){ $("#assignOverlay").classList.remove("show"); arm(false); assignCid=null; }

async function saveAssign(){
  const isCont = assignCid.startsWith("c") || assignCid.startsWith("pitch");
  let action;
  if(isCont){
    if(ccMode==="keys"){
      const up=$("#ccUp").value.trim(), down=$("#ccDown").value.trim();
      if(!up && !down){ closeAssign(); return; }
      action={cc:"keys", up, down};
    } else {
      action={cc:ccMode};
    }
  } else {
    const soft = $("#keyInput").value.trim();
    if(!soft){ closeAssign(); return; }
    if($("#velToggle").checked){
      const hard = $("#zHard").value.trim() || soft;
      const th = parseInt($("#zThresh").value)||64;
      action = {zones:[{vmax:th, key:soft, mode:curMode},{vmax:127, key:hard, mode:curMode}]};
    } else {
      action = {key:soft, mode:curMode};
    }
  }
  const res = await api().set_binding(assignCid, action);
  if(res && res.ok===false){ if(!isCont) $("#keyInput").style.borderColor="#ef4444"; return; }
  closeAssign(); await reloadBindings();
}

/* ---------- MIDI-learn (toggle, auto-times-out) ---------- */
let learnTimer=null, learnTimeout=null, learning=false;
async function toggleLearn(){
  if(learning){ stopLearn(); return; }
  learning=true;
  $("#learnBtn").classList.add("on");
  $("#learnToast").classList.add("show");
  await api().learn_start();
  learnTimer=setInterval(async()=>{
    const r=await api().learn_poll();
    if(r){ stopLearn(); openAssign(r.cid); }
  }, 110);
  learnTimeout=setTimeout(stopLearn, 20000);
}
function stopLearn(){
  learning=false;
  $("#learnBtn").classList.remove("on");
  if(learnTimer){ clearInterval(learnTimer); learnTimer=null; }
  if(learnTimeout){ clearTimeout(learnTimeout); learnTimeout=null; }
  $("#learnToast").classList.remove("show");
  try{ api().learn_cancel(); }catch(e){}
}

/* ---------- status polling ---------- */
let lastActive = new Set();
let closing = false;
let curUpdate = null, updateShown = false;
async function poll(){
  let st; try{ st=await api().state(); }catch(e){ return; }
  // status card
  const card=$("#statusCard"), pulse=$("#pulse");
  card.classList.toggle("run", st.running);
  card.classList.toggle("off", !st.running);
  pulse.classList.toggle("run", st.running);
  pulse.classList.toggle("off", !st.running);
  $("#statusTxt").textContent = (st.running ? S.running : S.stopped).toUpperCase();
  $("#startBtn").classList.toggle("on", st.running);
  $("#startBtn").querySelector("span").textContent = st.running ? S.stop : S.start;
  $("#lightsBtn").classList.toggle("on", st.lights);
  $("#devDot").classList.toggle("ok", st.connected);
  // highlight active/hit controls
  const now=new Set([...(st.active||[]), ...(st.hits||[])]);
  now.forEach(c=>{ if(!lastActive.has(c)) markActive(c,true); });
  lastActive.forEach(c=>{ if(!now.has(c)) markActive(c,false); });
  lastActive=now;
  if(st.oct_lo!=null) updateBand(st.oct_lo, st.oct_hi);
  if(st.update && !updateShown){
    curUpdate=st.update; updateShown=true;
    $("#updateText").textContent = (S.update_available||"Update available")+" v"+st.update.version;
    $("#updateBar").style.display="flex";
  }
  if(st.quit && !closing){
    closing=true;
    $("#closeTitle").textContent = (S.tray_quit||"Quit")+"…";
    $("#closing").classList.add("show");
    setTimeout(()=>{ try{ api().do_exit(); }catch(e){} }, 1050);
  }
}
function markActive(cid, on){
  const el=document.querySelector(`[data-cid="${cid}"]`);
  if(el) el.classList.toggle("active", on);
}

/* active octave band (follows the MiniLab octave shift) */
let lastOctLo=null;
function updateBand(lo, hi){
  $("#octLabel").textContent = "🎹 "+noteName(lo)+" – "+noteName(hi);
  $$("#piano .wkey, #piano .bkey").forEach(el=>{
    const n=parseInt(el.dataset.cid.split(":")[1]);
    el.classList.toggle("inband", n>=lo && n<=hi);
  });
  if(lo!==lastOctLo){
    lastOctLo=lo;
    const wrap=$(".pianowrap");
    const mid=$('#piano [data-cid="n0:'+(lo+12)+'"]') || $('#piano [data-cid="n0:'+lo+'"]');
    if(wrap && mid) wrap.scrollTo({left: mid.offsetLeft - wrap.clientWidth/2 + mid.offsetWidth/2, behavior:'smooth'});
  }
}

/* ---------- tutorial ---------- */
let tutI=0;
function renderTut(){
  const steps=S.tut||[]; const s=steps[tutI]||["","","",""];
  const il=$("#tutIllus"); il.textContent=s[0];
  il.style.animation='none'; void il.offsetWidth; il.style.animation='';
  $("#tutTitle").textContent=s[1];
  $("#tutBody").textContent=s[2];
  $("#tutEx").textContent=s[3]||"";
  const dots=$("#tutDots"); dots.innerHTML="";
  steps.forEach((_,i)=>{ const d=document.createElement("i"); if(i===tutI) d.className="on"; dots.appendChild(d); });
  $("#tutPrev").style.visibility = tutI>0 ? "visible":"hidden";
  $("#tutPrev").textContent=S.prev; $("#tutSkip").textContent=S.skip;
  $("#tutNext").textContent = tutI>=steps.length-1 ? S.done : S.next;
}
function openTut(i){ tutI=i||0; renderTut(); $("#tutOverlay").classList.add("show"); }
function closeTut(){ $("#tutOverlay").classList.remove("show"); try{ api().set_tutorial_seen(true); }catch(e){} }
function tutNext(){ const steps=S.tut||[]; if(tutI>=steps.length-1) closeTut(); else { tutI++; renderTut(); } }
function tutPrev(){ if(tutI>0){ tutI--; renderTut(); } }

/* ---------- in-app name / confirm modal (no ugly browser prompt) ---------- */
function modalName({title, placeholder="", value="", input=true, okText="", msg=""}){
  return new Promise(res=>{
    $("#nameTitle").textContent=title;
    const msgEl=$("#nameMsg"); msgEl.textContent=msg; msgEl.style.display=msg?"block":"none";
    const inp=$("#nameInput"); inp.style.display=input?"block":"none";
    inp.value=value; inp.placeholder=placeholder;
    $("#nameOk").textContent=okText||S.save; $("#nameCancel").textContent=S.cancel;
    const ov=$("#nameOverlay"); ov.classList.add("show");
    if(input) setTimeout(()=>{ inp.focus(); inp.select(); },30);
    const done=v=>{ ov.classList.remove("show"); $("#nameOk").onclick=$("#nameCancel").onclick=inp.onkeydown=ov.onclick=null; res(v); };
    const ok=()=>done(input ? inp.value.trim() : true);
    const cancel=()=>done(input ? null : false);
    $("#nameOk").onclick=ok; $("#nameCancel").onclick=cancel;
    inp.onkeydown=e=>{ if(e.key==="Enter"){e.preventDefault();ok();} else if(e.key==="Escape"){e.preventDefault();cancel();} };
    ov.onclick=e=>{ if(e.target.id==="nameOverlay") cancel(); };
  });
}
const askName=(title,ph)=>modalName({title,placeholder:ph,input:true,okText:S.create});
const askConfirm=(title,msg)=>modalName({title,msg,input:false,okText:S.delete});

/* ---------- wire up ---------- */
function bindUI(){
  $("#startBtn").onclick=async()=>{
    const st=await api().state();
    if(st.running) await api().stop_mapping(); else await api().start_mapping();
    poll();
  };
  $("#lightsBtn").onclick=async()=>{
    const on=$("#lightsBtn").classList.contains("on");
    await api().set_lights(!on); poll();
  };
  $("#learnBtn").onclick=toggleLearn;
  $("#refreshBtn").onclick=async()=>{ await fillDevices(); };
  $("#devSel").onchange=async e=>{ await api().set_device(e.target.value); };
  $("#langSel").onchange=async e=>{ await api().set_lang(e.target.value); location.reload(); };
  $("#profSel").onchange=async e=>{ await api().profile_switch(e.target.value); await reloadBindings(); };
  $("#newProfBtn").onclick=async()=>{
    const name=await askName(S.new_profile, S.new_profile_ph); if(!name) return;
    const r=await api().profile_new(name); if(r && r.ok){ await reloadAll(); }
  };
  $("#delProfBtn").onclick=async()=>{
    if(M.profiles.length<=1) return;
    const ok=await askConfirm(S.delete+" — "+M.active+"?", ""); if(!ok) return;
    await api().profile_delete(M.active); await reloadAll();
  };
  // modal
  $("#modeHold").onclick=()=>setMode("hold");
  $("#modeTap").onclick=()=>setMode("tap");
  $("#assignSave").onclick=saveAssign;
  $("#assignCancel").onclick=closeAssign;
  $("#assignRemove").onclick=async()=>{ if(assignCid){ await api().unbind(assignCid); closeAssign(); await reloadBindings(); } };
  $("#capBox").onclick=()=>arm(true);
  $("#keyInput").oninput=()=>{ $("#keyInput").style.borderColor=""; };
  $("#assignOverlay").onclick=e=>{ if(e.target.id==="assignOverlay") closeAssign(); };
  // tutorial + author
  $("#tutBtn").onclick=()=>openTut(0);
  $("#tgBtn").onclick=()=>api().open_url("https://t.me/universemusicrecords");
  $("#mailBtn").onclick=()=>api().open_url("mailto:doskin50@gmail.com");
  // support (TON)
  $("#copyTon").onclick=async()=>{
    try{ await navigator.clipboard.writeText(M.ton_address); }catch(e){}
    const b=$("#copyTon"), t=b.textContent; b.textContent=S.copied; setTimeout(()=>{b.textContent=t;},1200);
  };
  $("#sendTon").onclick=()=>api().open_url(M.ton_link);
  // update banner
  $("#updateDl").onclick=()=>{ if(curUpdate) api().open_url(curUpdate.url); };
  $("#updateLater").onclick=()=>{ $("#updateBar").style.display="none"; };
  $("#tutNext").onclick=tutNext;
  $("#tutPrev").onclick=tutPrev;
  $("#tutSkip").onclick=closeTut;
  $("#tutOverlay").onclick=e=>{ if(e.target.id==="tutOverlay") closeTut(); };
  // velocity zones
  $("#velToggle").onchange=()=>setVel($("#velToggle").checked);
  $("#zThresh").oninput=()=>{ $("#zThreshVal").textContent=$("#zThresh").value; };
  // knob/fader action mode
  $("#ccKeysBtn").onclick=()=>setCC("keys");
  $("#ccWheelBtn").onclick=()=>setCC("wheel");
  $("#ccVolBtn").onclick=()=>setCC("volume");
  // global key capture for assign (main soft key via capBox arm; other fields on focus)
  document.addEventListener("keydown", e=>{
    if(!$("#assignOverlay").classList.contains("show")) return;
    const ae=document.activeElement;
    if(ae && ["zHard","ccUp","ccDown"].includes(ae.id)){ const nm=keyName(e); if(nm){ e.preventDefault(); ae.value=nm; } return; }
    if(!armed) return;
    const nm=keyName(e);
    if(nm){ e.preventDefault(); $("#keyInput").value=nm; $("#capKey").textContent=nm.toUpperCase(); arm(false); }
  }, true);
  // injected keystrokes (space/enter) must NOT activate focused app buttons
  document.addEventListener("keydown", e=>{
    const t=e.target;
    if((e.code==="Space"||e.key==="Enter") && t && t.tagName==="BUTTON"
       && !$("#assignOverlay").classList.contains("show")
       && !$("#nameOverlay").classList.contains("show")){
      e.preventDefault();
    }
  }, true);
  // don't leave a button focused (so it can't be triggered by injected keys)
  document.addEventListener("click", e=>{ const b=e.target.closest("button"); if(b) setTimeout(()=>b.blur(),0); });
}

async function fillDevices(){
  const devs=await api().refresh_devices();
  const sel=$("#devSel"); sel.innerHTML="";
  devs.forEach(d=>{ const o=document.createElement("option"); o.value=d; o.textContent=d; sel.appendChild(o); });
  sel.value=M.device;
}
function fillProfiles(){
  const sel=$("#profSel"); sel.innerHTML="";
  M.profiles.forEach(p=>{ const o=document.createElement("option"); o.value=p; o.textContent=p; sel.appendChild(o); });
  sel.value=M.active;
}
function fillLangs(){
  const sel=$("#langSel"); sel.innerHTML="";
  M.langs.forEach(l=>{ const o=document.createElement("option"); o.value=l; o.textContent=l.toUpperCase(); sel.appendChild(o); });
  sel.value=M.lang;
}
function fillAuthor(){
  buildLogo($("#authLogo"));
  $("#aauthor").textContent = S.author + ": Оськин Даниил Андреевич";
}
function fillSupport(){
  $("#tonAddr").textContent = M.ton_address || "";
  $("#verTip").textContent = "MiniLab Key Deck v" + (M.version || "");
}

async function reloadAll(){
  M=await api().meta(); B=M.bindings; S=M.s;
  fillProfiles();
  buildPads(); buildPiano(); renderBindings();
}

function hideSplash(startedAt){
  const wait=Math.max(0, 1500-(Date.now()-startedAt));
  setTimeout(()=>{ const s=$("#splash"); if(s){ s.classList.add("hide"); setTimeout(()=>s.remove(),600); } }, wait);
}

async function init(){
  const t0=Date.now();
  buildLogo($("#splashLogo")); buildLogo($("#hdrLogo")); buildLogo($("#closeLogo"));
  M=await api().meta(); B=M.bindings; S=M.s;
  document.documentElement.lang=M.lang;
  applyStrings();
  fillLangs(); fillProfiles(); fillAuthor(); fillSupport(); await fillDevices();
  buildPads(); buildPiano(); renderBindings();
  dragScroll($(".pianowrap")); dragScroll($("#pads"));
  bindUI();
  poll(); setInterval(poll, 90);
  hideSplash(t0);
  if(!M.tutorial_seen) setTimeout(()=>openTut(0), 1750);
}

if(window.pywebview && window.pywebview.api) init();
else window.addEventListener("pywebviewready", init);
