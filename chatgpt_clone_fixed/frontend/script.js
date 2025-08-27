const backendInput = document.getElementById("backendUrl");
const chatDiv = document.getElementById("chat");
const input = document.getElementById("input");
const sendBtn = document.getElementById("send");
const modelSelect = document.getElementById("model");

backendInput.value = "http://127.0.0.1:8000";

function addMsg(role, text){
  const m = document.createElement("div"); m.className="msg";
  const who = document.createElement("div"); who.className="who"; who.textContent = role==="you"?"You":"AI";
  const bubble = document.createElement("div"); bubble.className="bubble"; bubble.textContent = text;
  m.appendChild(who); m.appendChild(bubble);
  chatDiv.appendChild(m);
  chatDiv.scrollTop = chatDiv.scrollHeight;
}

async function send(){
  const url = (backendInput.value||"http://127.0.0.1:8000").replace(/\/+$/,"");
  const text = input.value.trim();
  if(!text) return;
  addMsg("you", text);
  input.value = "";
  sendBtn.disabled = true;
  try{
    const res = await fetch(url+"/chat", {
      method:"POST",
      headers:{"Content-Type":"application/json"},
      body: JSON.stringify({ text, model: modelSelect.value })
    });
    if(!res.ok){
      const j = await res.json().catch(()=>({detail:res.statusText}));
      throw new Error(j.detail || JSON.stringify(j));
    }
    const j = await res.json();
    addMsg("ai", j.reply);
  }catch(e){
    addMsg("ai", "Error: " + e.message);
  }finally{
    sendBtn.disabled = false;
  }
}

sendBtn.addEventListener("click", send);
input.addEventListener("keydown", (e)=>{ if(e.key==="Enter") send(); });
