console.log("JS Connected");

document.getElementById("chatbot-icon").onclick = function () {
    document.getElementById("chat-window").style.display = "flex";
};

document.getElementById("send-btn").onclick = sendMessage;

function sendMessage() {
    let input = document.getElementById("user-input");
    let text = input.value.trim();
    if (text === "") return;

    input.value = "";
    addMessage("You", text);

    fetch("http://127.0.0.1:5000/chat", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text: text })
    })
    .then(res => res.json())
    .then(data => {
        console.log("Server reply:", data);
        addMessage("TVS Bot", data.reply);
    })
    .catch(err => console.log("Error:", err));
}

function addMessage(sender, msg) {
    let chat = document.getElementById("chat-body");
    chat.innerHTML += `<p><b>${sender}:</b> ${msg}</p>`;
    chat.scrollTop = chat.scrollHeight;
}
