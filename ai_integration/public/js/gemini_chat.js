frappe.pages['gemini-chat'].on_page_load = function (wrapper) {
    let page = frappe.ui.make_app_page({
        parent: wrapper,
        title: 'Gemini Chat',
        single_column: true
    });

    let $container = $(`
        <div style="display:flex; flex-direction:column; height:80vh;">
            <div id="chat-box" style="flex:1; overflow:auto; border:1px solid #ddd; padding:10px; margin-bottom:10px;"></div>

            <div style="display:flex; gap:10px;">
                <input id="chat-input" class="form-control" placeholder="Type message..." />
                <button class="btn btn-primary" id="send-btn">Send</button>
            </div>
        </div>
    `);

    $(page.body).html($container);

    $('#send-btn').click(sendMessage);

    $('#chat-input').keypress(function (e) {
        if (e.which === 13) sendMessage();
    });

    function sendMessage() {
        let msg = $('#chat-input').val();
        if (!msg) return;

        appendMessage("You", msg);
        $('#chat-input').val("");

        frappe.call({
            method: "ai_integration.api.gemini_chat.ask_gemini",
            args: { message: msg },
            callback: function (r) {
                appendMessage("AI", r.message || "No response");
            }
        });
    }

    function appendMessage(sender, text) {
        $('#chat-box').append(`
            <div style="margin:5px 0;">
                <b>${sender}:</b> ${text}
            </div>
        `);

        $('#chat-box').scrollTop($('#chat-box')[0].scrollHeight);
    }
};