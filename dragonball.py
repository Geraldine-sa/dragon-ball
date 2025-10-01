<!DOCTYPE html>
<html>
<head>
  <style>
    body {
      background-color: #f0f8ff;
      overflow: hidden;
      margin: 0;
    }
    .sunflower, .balloon {
      position: absolute;
      animation: fall 5s linear infinite;
    }
    .sunflower {
      width: 50px;
      height: 50px;
      background-image: url('https://cdn-icons-png.flaticon.com/512/616/616408.png');
      background-size: cover;
    }
    .balloon {
      width: 40px;
      height: 60px;
      background-image: url('https://cdn-icons-png.flaticon.com/512/3468/3468464.png');
      background-size: cover;
    }
    @keyframes fall {
      0% {
        top: -100px;
        transform: rotate(0deg);
      }
      100% {
        top: 100vh;
        transform: rotate(360deg);
      }
    }
  </style>
</head>
<body>

<script>
  for (let i = 0; i < 20; i++) {
    let el = document.createElement("div");
    el.className = Math.random() > 0.5 ? "sunflower" : "balloon";
    el.style.left = Math.random() * 100 + "vw";
    el.style.animationDuration = 4 + Math.random() * 3 + "s";
    document.body.appendChild(el);
  }
</script>

</body>
</html>
