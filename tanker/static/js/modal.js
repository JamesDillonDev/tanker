// modal.js - Handles modal logic for Tanker UI
window.modelSocket.on("connect", function(){console.log("[Modal] Socket connected");});
window.modelSocket.on("disconnect", function(){console.log("[Modal] Socket disconnected");});
window.openModelModal = function(){ console.log("[Modal] Button pressed"); window.modelSocket.emit("show_modal_request"); };
document.addEventListener("DOMContentLoaded", function(){
  var modal = document.getElementById("model-modal");
  var contentDiv = document.getElementById("model-content");
  // Add test button for diagnostics
  var testBtn = document.createElement("button");
  testBtn.innerText = "Test Modal";
  testBtn.style.position = "fixed";
  testBtn.style.top = "16px";
  testBtn.style.right = "16px";
  testBtn.style.zIndex = "10000";
  testBtn.onclick = function(){ window.openModelModal(); };
  document.body.appendChild(testBtn);
  window.modelSocket.on("modal", function(data){
    console.log("[Modal] Received modal event:", data);
    if (modal && contentDiv) {
      modal.style.display = data.show ? "flex" : "none";
      contentDiv.innerHTML = data.content || "";
      if (data.show) {
        // Optionally, focus the iframe if present
        var iframe = contentDiv.querySelector("iframe");
        if (iframe) { iframe.focus(); }
      }
    }
  });
});
