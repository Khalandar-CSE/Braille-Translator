// Web Speech API integration and UI wiring
let recognition = null;
let recording = false;
const micBtn = document.getElementById("micBtn");
const micLabel = document.getElementById("micLabel");
const recordingDot = document.getElementById("recordingDot");
const voiceText = document.getElementById("voiceText");
const sendVoice = document.getElementById("sendVoice");
const copyVoice = document.getElementById("copyVoice");
const brailleOutput = document.getElementById("brailleOutput");
const downloadBraille = document.getElementById("downloadBraille");
const copyBtn = document.getElementById("copyBtn");
const clearText = document.getElementById("clearText");
const text_input = document.getElementById("text_input");

// Initialize Web Speech API (only Chrome/Edge reliable)
if (!('webkitSpeechRecognition' in window) && !('SpeechRecognition' in window)) {
  micBtn.disabled = true;
  micLabel.innerText = "Microphone not supported";
} else {
  const SpeechRecognition = window.SpeechRecognition || window.webkitSpeechRecognition;
  recognition = new SpeechRecognition();
  recognition.continuous = true;
  recognition.interimResults = true;
  recognition.lang = 'en-US';

  recognition.onresult = (event) => {
    let interim = '';
    let final = '';
    for (let i = event.resultIndex; i < event.results.length; ++i) {
      if (event.results[i].isFinal) final += event.results[i][0].transcript;
      else interim += event.results[i][0].transcript;
    }
    voiceText.value = final + interim;
  };
  recognition.onerror = (e) => { console.error("Speech recognition error", e); };
}

// mic button toggle
micBtn.addEventListener("click", () => {
  if (!recognition) return;
  if (!recording) {
    recognition.start();
    recording = true;
    micLabel.innerText = "Stop Recording";
    recordingDot.classList.remove("hidden");
  } else {
    recognition.stop();
    recording = false;
    micLabel.innerText = "Start Recording";
    recordingDot.classList.add("hidden");
  }
});

// Convert voice (send text to backend)
sendVoice.addEventListener("click", async () => {
  const txt = voiceText.value.trim();
  if (!txt) return alert("No transcription available. Speak first.");
  const resp = await fetch("/convert_voice", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text: txt })
  });
  const data = await resp.json();
  brailleOutput.value = data.braille;
  downloadBraille.value = data.braille;
});

// Copy to text area
copyVoice.addEventListener("click", () => {
  if (!voiceText.value) return;
  document.getElementById("text_input").value = voiceText.value;
});

// Copy braille output
copyBtn.addEventListener("click", () => {
  if (!brailleOutput.value) return;
  navigator.clipboard.writeText(brailleOutput.value).then(()=>{
    alert("Braille copied to clipboard");
  });
});

// clear text area
clearText.addEventListener("click", ()=>{ text_input.value = ""; });

// When text form is submitted, set brailleOutput from server response by letting server render result page
// But for convenience we can also hook simple client-side conversion by calling the /convert_voice endpoint after copy to text
document.getElementById("textForm").addEventListener("submit", (e)=>{
  // allow normal form post to server for the first version
});
