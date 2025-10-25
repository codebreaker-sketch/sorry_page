import streamlit as st
import streamlit.components.v1 as components

# Page configuration
st.set_page_config(page_title="Sorry from Wasay 💕", layout="centered")

# HTML code (same as your original)
html_code = """
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Sorry from Wasay 💕</title>
  <style>
    body {
      margin: 0;
      height: 100vh;
      background: linear-gradient(135deg, #a8edea, #fed6e3);
      display: flex;
      flex-direction: column;
      justify-content: center;
      align-items: center;
      font-family: 'Poppins', sans-serif;
      color: #333;
      overflow: hidden;
      position: relative;
      text-align: center;
    }

    h1 {
      font-size: 1.8rem;
      margin-bottom: 20px;
      line-height: 1.4;
    }

    button {
      background-color: #ff99bb;
      border: none;
      padding: 12px 24px;
      border-radius: 30px;
      color: white;
      font-size: 1rem;
      cursor: pointer;
      box-shadow: 0 0 10px rgba(255, 182, 193, 0.8);
      transition: all 0.3s ease;
    }

    button:hover {
      background-color: #ff7fa3;
      transform: scale(1.1);
    }

    .game-area {
      display: none;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      gap: 10px;
    }

    .heart-game {
      position: relative;
      width: 100vw;
      height: 55vh;
      overflow: hidden;
    }

    .floating-heart {
      position: absolute;
      width: 40px;
      height: 40px;
      background: pink;
      transform: rotate(45deg);
      cursor: pointer;
      animation: floatRandom 4s linear forwards;
    }

    .floating-heart::before, .floating-heart::after {
      content: "";
      position: absolute;
      width: 40px;
      height: 40px;
      background: pink;
      border-radius: 50%;
    }

    .floating-heart::before { top: -20px; left: 0; }
    .floating-heart::after { left: 20px; top: 0; }

    @keyframes floatRandom {
      from { transform: translateY(100vh) rotate(45deg); opacity: 0.8; }
      to { transform: translateY(-10vh) rotate(45deg); opacity: 0; }
    }

    .bunny {
      display: none;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      animation: fadeIn 1s ease-in;
      z-index: 10;
    }

    @keyframes fadeIn {
      from {opacity: 0; transform: scale(0.9);}
      to {opacity: 1; transform: scale(1);}
    }

    .bunny-body {
      position: relative;
      width: 120px;
      height: 160px;
      background: #fff;
      border-radius: 60px 60px 50px 50px;
      box-shadow: 0 0 20px rgba(255,182,193,0.6);
      margin-bottom: 15px;
    }

    .ear {
      position: absolute;
      width: 35px;
      height: 80px;
      background: #fff;
      border-radius: 50px;
      top: -60px;
      box-shadow: inset 0 0 0 8px #ffd6e9;
    }
    .ear.left { left: 10px; transform: rotate(-10deg); }
    .ear.right { right: 10px; transform: rotate(10deg); }

    .eye {
      position: absolute;
      width: 12px;
      height: 12px;
      background: #555;
      border-radius: 50%;
      top: 50px;
      animation: blink 3s infinite;
    }
    .eye.left { left: 30px; }
    .eye.right { right: 30px; }

    @keyframes blink {
      0%, 90%, 100% { transform: scaleY(1); }
      95% { transform: scaleY(0.1); }
    }

    .nose {
      position: absolute;
      top: 70px;
      left: 50%;
      transform: translateX(-50%);
      width: 10px;
      height: 10px;
      background: pink;
      border-radius: 50%;
    }

    .mouth {
      position: absolute;
      top: 80px;
      left: 50%;
      transform: translateX(-50%);
      width: 30px;
      height: 15px;
      border-bottom: 3px solid #999;
      border-radius: 0 0 30px 30px;
    }

    .paw {
      position: absolute;
      width: 30px;
      height: 30px;
      background: #fff;
      border-radius: 50%;
      bottom: -15px;
      box-shadow: inset 0 0 0 5px #ffd6e9;
    }
    .paw.left { left: 15px; animation: wave 2s ease-in-out infinite; transform-origin: top center; }
    .paw.right { right: 15px; }

    @keyframes wave {
      0%, 100% { transform: rotate(0deg); }
      50% { transform: rotate(15deg); }
    }

    .hearts, .bubbles {
      position: absolute;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      overflow: hidden;
      pointer-events: none;
    }

    .heart {
      position: absolute;
      bottom: 0;
      width: 20px;
      height: 20px;
      background: pink;
      transform: rotate(45deg);
      animation: floatUp 3s ease-in infinite;
    }

    .heart::before,
    .heart::after {
      content: '';
      position: absolute;
      width: 20px;
      height: 20px;
      background: pink;
      border-radius: 50%;
    }

    .heart::before { top: -10px; left: 0; }
    .heart::after { left: 10px; top: 0; }

    @keyframes floatUp {
      0% { transform: translateY(0) rotate(45deg); opacity: 1; }
      100% { transform: translateY(-600px) rotate(45deg); opacity: 0; }
    }

    .bubble {
      position: absolute;
      bottom: 0;
      background-color: rgba(255, 255, 255, 0.8);
      border-radius: 50px;
      padding: 8px 16px;
      font-size: 0.9rem;
      color: #444;
      animation: riseUp 5s linear forwards;
      box-shadow: 0 0 10px rgba(255, 192, 203, 0.6);
      white-space: nowrap;
    }

    @keyframes riseUp {
      0% { transform: translateY(0) scale(0.8); opacity: 1; }
      100% { transform: translateY(-700px) scale(1.2); opacity: 0; }
    }

    footer {
      position: absolute;
      bottom: 10px;
      font-size: 0.9rem;
      color: #555;
    }
  </style>
</head>
<body>

  <audio id="bgMusic" loop>
    <source src="https://cdn.pixabay.com/download/audio/2023/03/09/audio_11e3b97c49.mp3?filename=cute-love-14719.mp3" type="audio/mp3">
  </audio>

  <h1 id="introText">Hey <span id="herName">Hareem</span>... 💕<br>I think I owe you a little apology 🥺</h1>
  <button id="startBtn" onclick="startGame()">Click me?</button>

  <div class="game-area" id="gameArea">
    <h2>Catch 3 floating hearts to unlock my apology 💗</h2>
    <div class="heart-game" id="heartGame"></div>
  </div>

  <div class="bunny" id="bunnyDiv">
    <div class="bunny-body">
      <div class="ear left"></div>
      <div class="ear right"></div>
      <div class="eye left"></div>
      <div class="eye right"></div>
      <div class="nose"></div>
      <div class="mouth"></div>
      <div class="paw left"></div>
      <div class="paw right"></div>
    </div>
    <h2>Sorry Hareem for going ghost mode 🐰💌<br>
    I missed you more than my code compiler!<br><br>
    – <b>Wassay 💗</b></h2>
  </div>

  <div class="hearts" id="hearts"></div>
  <div class="bubbles" id="bubbles"></div>

  <footer>Made with 💖 by Wassay for Hareem 💕</footer>

  <script>
    const herName = "Hareem";
    document.getElementById("herName").innerText = herName;

    let score = 0;

    function startGame() {
      document.getElementById("introText").style.display = "none";
      document.getElementById("startBtn").style.display = "none";
      document.getElementById("gameArea").style.display = "flex";
      document.getElementById("bgMusic").play();
      spawnHeart();
      const gameInterval = setInterval(() => {
        spawnHeart();
        if (score >= 3) {
          clearInterval(gameInterval);
          showBunny();
        }
      }, 1500);
    }

    function spawnHeart() {
      const heartGame = document.getElementById("heartGame");
      const heart = document.createElement("div");
      heart.className = "floating-heart";
      heart.style.left = Math.random() * 80 + "vw";
      heart.onclick = function() {
        score++;
        heart.remove();
        if (score >= 3) {
          setTimeout(() => {
            document.getElementById("gameArea").style.display = "none";
            showBunny();
          }, 500);
        }
      };
      heartGame.appendChild(heart);
      setTimeout(() => heart.remove(), 4000);
    }

    function showBunny() {
      document.getElementById('bunnyDiv').style.display = 'flex';
      generateHearts();
      generateBubbles();
      setInterval(generateBubbles, 2000);
    }

    function generateHearts() {
      const hearts = document.getElementById('hearts');
      for (let i = 0; i < 15; i++) {
        let heart = document.createElement('div');
        heart.className = 'heart';
        heart.style.left = Math.random() * 100 + 'vw';
        heart.style.animationDuration = 2 + Math.random() * 3 + 's';
        hearts.appendChild(heart);
        setTimeout(() => heart.remove(), 3000);
      }
    }

    function generateBubbles() {
      const bubbles = document.getElementById('bubbles');
      const bubble = document.createElement('div');
      bubble.className = 'bubble';
      bubble.innerText = "I'm sorry 💖 Sarkar";
      bubble.style.left = Math.random() * 80 + 'vw';
      bubble.style.animationDuration = 4 + Math.random() * 3 + 's';
      bubbles.appendChild(bubble);
      setTimeout(() => bubble.remove(), 6000);
    }
  </script>
</body>
</html>
"""

# Display it
components.html(html_code, height=900, scrolling=False)