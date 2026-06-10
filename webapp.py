import streamlit as st
import streamlit.components.v1 as components

# 1. Chuyển cấu hình sang dạng "wide" để lấy không gian tối đa
st.set_page_config(
    page_title="Trạm Tiếp Năng Lượng 🚀",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# 2. Hack CSS của Streamlit để loại bỏ toàn bộ khoảng trắng, lề (padding) mặc định
st.markdown("""
    <style>
        /* Ẩn header và menu mặc định của Streamlit */
        #MainMenu {visibility: hidden;}
        header {visibility: hidden;}
        footer {visibility: hidden;}
        
        /* Triệt tiêu padding của khối block-container */
        .block-container {
            padding-top: 0rem !important;
            padding-bottom: 0rem !important;
            padding-left: 0rem !important;
            padding-right: 0rem !important;
            max-width: 100% !important;
        }
        
        /* Đảm bảo element chứa iframe không bị giới hạn */
        [data-testid="stVerticalBlock"] > div {
            padding: 0px !important;
        }
        
        /* Ép phần hiển thị iframe chiếm trọn 100% viewport */
        iframe {
            position: fixed;
            top: 0;
            left: 0;
            width: 100vw !important;
            height: 100vh !important;
            border: none;
            z-index: 999999;
        }
    </style>
""", unsafe_allow_html=True)

html_code = """
<!DOCTYPE html>
<html lang="vi">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Trạm Tiếp Năng Lượng 🚀</title>
    <script src="https://cdn.jsdelivr.net/npm/canvas-confetti@1.5.1/dist/confetti.browser.min.js"></script>
    <style>
        html, body {
            width: 100%;
            height: 100%;
            margin: 0;
            padding: 0;
            overflow-x: hidden;
        }
        body {
            background: linear-gradient(135deg, #ff9a9e 0%, #fecfef 99%);
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            display: flex;
            justify-content: center;
            align-items: center;
            min-height: 100vh;
            position: relative;
        }
        .bubble {
            position: absolute;
            bottom: -50px;
            background: rgba(255, 255, 255, 0.35);
            border-radius: 50%;
            animation: floatUp 8s infinite linear;
            pointer-events: none;
        }
        @keyframes floatUp {
            0% { transform: translateY(0) scale(1); opacity: 1; }
            100% { transform: translateY(-110vh) scale(1.2); opacity: 0; }
        }
        .card {
            background: rgba(255, 255, 255, 0.95);
            padding: 35px 20px;
            border-radius: 25px;
            box-shadow: 0 15px 35px rgba(225, 112, 112, 0.2);
            text-align: center;
            max-width: 360px;
            width: 90%;
            border: 4px dashed #ffb3b3;
            position: relative;
            z-index: 10;
            margin: 20px auto;
            animation: popUp 0.5s cubic-bezier(0.175, 0.885, 0.32, 1.275);
        }
        h1 { color: #ff6b6b; font-size: 25px; margin-bottom: 5px; cursor: pointer; user-select: none; }
        .subtitle { color: #777; font-size: 14px; margin-top: 0; font-style: italic; }
        button {
            background: linear-gradient(135deg, #ff758c 0%, #ff7eb3 100%);
            color: white;
            border: none;
            padding: 16px 20px;
            font-size: 16px;
            font-weight: bold;
            border-radius: 50px;
            cursor: pointer;
            box-shadow: 0 6px 20px rgba(255, 117, 140, 0.4);
            transition: 0.3s ease;
            margin-top: 25px;
            width: 100%;
        }
        button:hover { transform: scale(1.05); }
        .next-btn {
            background: linear-gradient(135deg, #6c5ce7 0%, #a29bfe 100%);
            box-shadow: 0 6px 20px rgba(108, 92, 231, 0.3);
        }
        .hidden { display: none !important; }
        .confetti-text { font-size: 19px; font-weight: bold; color: #ff6b6b; margin-bottom: 12px; }
        p { color: #444; line-height: 1.6; font-size: 15px; }
        
        /* Tarot Section */
        .tarot-section { margin-top: 15px; }
        .tarot-title { font-size: 15px; font-weight: bold; color: #6c5ce7; margin-bottom: 20px; }
        .tarot-container { display: flex; justify-content: center; gap: 15px; margin-bottom: 20px; perspective: 1000px; }
        .tarot-card { width: 85px; height: 135px; position: relative; transform-style: preserve-3d; transition: transform 0.6s ease; cursor: pointer; }
        .tarot-card.flipped { transform: rotateY(180deg); }
        .card-face { position: absolute; width: 100%; height: 100%; backface-visibility: hidden; border-radius: 8px; box-shadow: 0 4px 8px rgba(0,0,0,0.15); border: 2px solid #fff; }
        .card-back { background: #2c2c54 url('https://www.transparenttextures.com/patterns/asfalt-dark.png'); display: flex; align-items: center; justify-content: center; color: #ffd1dd; font-size: 24px; }
        .card-front { background: #fff; transform: rotateY(180deg); display: flex; align-items: center; justify-content: center; overflow: hidden; }
        .card-front img { width: 100%; height: 100%; object-fit: cover; border-radius: 6px; }
        #tarotResult { background: #f0edff; padding: 15px; border-radius: 12px; border: 1px solid #dcd6ff; color: #5f27cd; font-size: 14px; line-height: 1.5; text-align: left; margin-top: 15px; }
        
        /* Wish & Hug Sections */
        .wish-box { background: #fff6fa; padding: 20px; border-radius: 15px; border: 2px dashed #ffb6c1; }
        .wish-box h3 { margin: 0 0 10px 0; font-size: 16px; color: #ff5f8a; }
        #wishText, #hugMessage { margin-top: 20px; color: #ff5f8a; font-weight: bold; min-height: 35px; font-size: 16px; }
        #finalLetterText { margin-top: 20px; background: #fffaf0; padding: 15px; border-radius: 12px; border: 1px dashed #f3a683; text-align: left; }
        
        @keyframes popUp { from { opacity: 0; transform: scale(0.9); } to { opacity: 1; transform: scale(1); } }
    </style>
</head>
<body>

<div class="bubble" style="left: 15%; width: 30px; height: 30px;"></div>
<div class="bubble" style="left: 45%; width: 40px; height: 40px; animation-delay: 2s;"></div>
<div class="bubble" style="left: 75%; width: 25px; height: 25px; animation-delay: 4s;"></div>

<div id="step1" class="card">
    <h1 id="logo">Trạm Tiếp Năng Lượng 🚀</h1>
    <p class="subtitle">From chị Mẫn Tuệ with love</p>
    <p style="margin-top: 20px; font-size: 14px; color: #666;">Một món quà nho nhỏ dành tặng em... ✨</p>
    <button onclick="goToStep(2)">BƯỚC VÀO TRẠM NĂNG LƯỢNG 🔮</button>
</div>

<div id="step2" class="card hidden">
    <h1>Trạm Tiếp Năng Lượng 🚀</h1>
    <p class="subtitle">From chị Mẫn Tuệ with love</p>
    <button id="giftButton" onclick="openGift()">BẤM ĐỂ NHẬN QUÀ 🎁</button>
    <div id="giftContent" class="hidden">
        <div class="confetti-text">🎉✨ CHÚC EM BÉ ĐỖ NGUYỆN VỌNG 1 NHA! ✨🎉</div>
        <p>Cứ tự tin làm bài hết sức mình. Chúc cho những nỗ lực của em ngày hôm nay sẽ không bao giờ trở thành điều hối tiếc trong tương lai. Cả nhà đợi tin vui của em. Thương em nhiều! 💖</p>
        <button class="next-btn" onclick="goToStep(3)">TIẾP TỤC HÀNH TRÌNH ✨</button>
    </div>
</div>

<div id="step3" class="card hidden">
    <h1>Trạm Tiếp Năng Lượng 🚀</h1>
    <p class="subtitle">From chị Mẫn Tuệ with love</p>
    <div class="tarot-section">
        <div class="tarot-title">🔮 CHẠM VÀO 1 LÁ BÀI ĐỂ LẬT MỞ THÔNG ĐIỆP 🔮</div>
        <div class="tarot-container">
            <div class="tarot-card" onclick="flipTarot(this, 0)">
                <div class="card-face card-back">🔮</div>
                <div class="card-face card-front">
                    <img src="https://images.unsplash.com/photo-1601049541289-9b1b7bbbfe19?w=200" alt="The Sun">
                </div>
            </div>
            <div class="tarot-card" onclick="flipTarot(this, 1)">
                <div class="card-face card-back">🔮</div>
                <div class="card-face card-front">
                    <img src="https://images.unsplash.com/photo-1518709268805-4e9042af9f23?w=200" alt="The Star">
                </div>
            </div>
            <div class="tarot-card" onclick="flipTarot(this, 2)">
                <div class="card-face card-back">🔮</div>
                <div class="card-face card-front">
                    <img src="https://images.unsplash.com/photo-1579783900882-c0d3dad7b119?w=200" alt="The Magician">
                </div>
            </div>
        </div>
        <div id="tarotResult" class="hidden"></div>
        <button id="tarotNextBtn" class="next-btn hidden" onclick="goToStep(4)">ĐẾN HŨ NĂNG LƯỢNG 🫙</button>
    </div>
</div>

<div id="step4" class="card hidden">
    <h1>Trạm Tiếp Năng Lượng 🚀</h1>
    <p class="subtitle">From chị Mẫn Tuệ with love</p>
    <div class="wish-box">
        <h3>🫙 HŨ NĂNG LƯỢNG KHẨN CẤP</h3>
        <p style="font-size: 14px; margin: 5px 0;">Nếu thấy hồi hộp, hãy bốc một mẩu giấy nhé ✨</p>
        <button onclick="drawWish()">BỐC THĂM 🌷</button>
        <div id="wishText"></div>
    </div>
    <button id="wishNextBtn" class="next-btn hidden" onclick="goToStep(5)">ÔM BÉ MỘT CÁI 🫂</button>
</div>

<div id="step5" class="card hidden">
    <h1>Trạm Tiếp Năng Lượng 🚀</h1>
    <p class="subtitle">From chị Mẫn Tuệ with love</p>
    <p style="font-size: 14px; color: #666;">Ngày mai đi thi mà cảm thấy căng thẳng, hãy nhớ rằng ở nhà có người đang cầu nguyện cho em đóoo</p>
    <button onclick="giveHug()">🫂 EM CẦN MỘT CÁI ÔM</button>
    <div id="hugMessage"></div>
    <button id="hugNextBtn" class="next-btn hidden" onclick="goToStep(6)">💌 ĐỌC BỨC THƯ CUỐI CÙNG</button>
</div>

<div id="step6" class="card hidden">
    <h1>Trạm Tiếp Năng Lượng 🚀</h1>
    <p class="subtitle">From chị Mẫn Tuệ with love</p>
    <button id="letterBtn" onclick="openFinalLetter()">💌 MỞ THƯ CHƯA GỬI</button>
    <div id="finalLetterText" class="hidden">
        <p>Nếu em đang đọc đến đây thì có lẽ em đã khám phá gần hết món quà này rồi.</p>
        <p>Chị chỉ muốn nói rằng: Điểm số rất quan trọng. Nhưng em còn quan trọng hơn.</p>
        <p>Dù kết quả thế nào đi nữa, chị mong em vẫn sẽ tự hào về chính mình. Vì đối với chị, mọi nỗ lực của em đáng trân quý hơn tất cả. 💖</p>
    </div>
</div>

<audio id="bgMusic" src="https://files.catbox.moe/axa1mx.mp3" loop preload="auto"></audio>

<script>
    const music = document.getElementById('bgMusic');
    let hasDrawnTarot = false;
    let secretCount = 0;

    const wishes = [
        "🌸 Em đã đi xa hơn em nghĩ rất nhiều rồi.",
        "🌷 Chỉ cần làm hết sức là đủ.",
        "☀️ Không ai có thể lấy đi những nỗ lực em đã bỏ ra.",
        "🩷 Có người đang âm thầm tự hào về em.",
        "✨ Hôm nay em tỏa sáng hơn em tưởng đó.",
        "🌙 Take a deep breath, em làm được mà.",
        "🍀 May mắn đang đứng cạnh em."
    ];

    const hugs = [
        "🫂 Ôm em một cái thật chặt nè.",
        "🫂 Mọi chuyện rồi sẽ ổn thôi.",
        "🫂 Em không phải chiến đấu một mình đâu.",
        "🫂 Chị ở đây cổ vũ em."
    ];

    const tarotMessages = [
        "🔮 <b>[The Sun]:</b> Năng lượng nội tại của bạn đang rực rỡ nhất. Mọi sự nỗ lực thời gian qua sắp gặt hái quả ngọt. Hãy tự tin vì may mắn đang đứng về phía bạn! ☀️",
        "🔮 <b>[The Star]:</b> Thông điệp chữa lành tuyệt đối. Hãy buông bỏ lo lắng, khi tâm em tĩnh lặng, trí tuệ sẽ đạt đỉnh cao nhất. Đề thi sẽ phản chiếu đúng những gì em đã học! ✨",
        "🔮 <b>[The Magician]:</b> Em đã hội tụ đầy đủ mọi 'vũ khí' và năng lực cần thiết để chinh phục thử thách. Trực giác của em đang mạnh mẽ hơn bao giờ hết. 🎯",
        "🔮 <b>[The Wheel of Fortune]:</b> Bánh xe số phận dịch chuyển mang đến vận trình hanh thông. Vũ trụ đền đáp chuỗi ngày thức khuya dậy sớm trọn vẹn nhất cho em! 🍀"
    ];

    function goToStep(stepNumber) {
        for (let i = 1; i <= 6; i++) {
            const card = document.getElementById('step' + i);
            if (card) card.classList.add('hidden');
        }
        document.getElementById('step' + stepNumber).classList.remove('hidden');
        
        if (stepNumber === 2) {
            music.currentTime = 42;
            music.play().catch(e => console.log("Trình duyệt chặn phát nhạc tự động:", e));
        }
    }

    function openGift() {
        document.getElementById('giftButton').classList.add('hidden');
        document.getElementById('giftContent').classList.remove('hidden');
        confetti({ particleCount: 120, spread: 80, origin: { y: 0.6 } });
        confetti({ spread: 360, ticks: 50, gravity: 0, decay: 0.94, startVelocity: 30, colors: ['FFEBB4', 'FFB84C', 'F16767'], particleCount: 40, scalar: 1.2, shapes: ['heart'] });
    }

    function flipTarot(cardElement, index) {
        if (hasDrawnTarot) return;
        hasDrawnTarot = true;
        cardElement.classList.add('flipped');
        const randomIndex = Math.floor(Math.random() * tarotMessages.length);
        const resultDiv = document.getElementById('tarotResult');
        setTimeout(() => {
            resultDiv.innerHTML = tarotMessages[randomIndex];
            resultDiv.classList.remove('hidden');
            document.getElementById('tarotNextBtn').classList.remove('hidden');
            confetti({ particleCount: 50, angle: 90, spread: 60, origin: { y: 0.7 } });
        }, 350);
    }

    function drawWish(){
        let random = Math.floor(Math.random() * wishes.length);
        document.getElementById("wishText").innerHTML = wishes[random];
        document.getElementById('wishNextBtn').classList.remove('hidden');
        confetti({ particleCount: 20, spread: 40 });
    }

    function giveHug(){
        let random = Math.floor(Math.random() * hugs.length);
        document.getElementById("hugMessage").innerHTML = hugs[random];
        document.getElementById('hugNextBtn').classList.remove('hidden');
        confetti({ particleCount: 40, spread: 60 });
    }

    function openFinalLetter(){
        document.getElementById('letterBtn').classList.add('hidden');
        document.getElementById("finalLetterText").classList.remove("hidden");
        confetti({ particleCount: 150, spread: 100 });
    }

    document.getElementById("logo").addEventListener("click", () => {
        secretCount++;
        if (secretCount === 5) {
            alert("🌟 Achievement Unlocked 🌟\\n\\nNgười được vũ trụ yêu quý");
            confetti({ particleCount: 200, spread: 120 });
            secretCount = 0;
        }
    });
</script>

</body>
</html>
"""

# 3. Ép iframe nhận giá trị chiều rộng/chiều cao động theo cấu hình CSS hack bên trên
components.html(html_code, height=0, scrolling=False)