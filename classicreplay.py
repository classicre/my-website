from flask import Flask, render_template_string

app = Flask(__name__)

html = """

<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">

<title>Classic Replay</title>

<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@700;800&display=swap" rel="stylesheet">
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@500;700&display=swap" rel="stylesheet">

<style>

*{
    margin:0;
    padding:0;
    box-sizing:border-box;
    scroll-behavior:smooth;
}

body{
    background:black;
    color:white;
    overflow-x:hidden;
    font-family:'Barlow Condensed',sans-serif;
}

/* LOADING SCREEN */

#loader{
    position:fixed;
    inset:0;
    background:black;
    display:flex;
    justify-content:center;
    align-items:center;
    z-index:9999;
    animation:fadeOut 1s forwards;
    animation-delay:3s;
}

.controller{
    font-size:7rem;
    animation:pulse 1.8s infinite;
}

@keyframes pulse{
    0%{
        transform:scale(1);
        opacity:0.4;
    }

    50%{
        transform:scale(1.15);
        opacity:1;
    }

    100%{
        transform:scale(1);
        opacity:0.4;
    }
}

@keyframes fadeOut{
    to{
        opacity:0;
        visibility:hidden;
    }
}

/* MENU */

.menu-button{
    position:fixed;
    top:20px;
    left:20px;
    z-index:2000;
    cursor:pointer;
    display:flex;
    flex-direction:column;
    gap:6px;
}

.menu-button span{
    width:35px;
    height:4px;
    background:white;
    border-radius:20px;
    transition:0.3s;
}

/* SIDEBAR */

#sidebar{
    position:fixed;
    top:0;
    left:-260px;
    width:250px;
    height:100vh;
    background:rgba(0,0,0,0.95);
    backdrop-filter:blur(10px);
    padding-top:120px;
    transition:0.4s;
    z-index:1500;
    border-right:3px solid #0047ab;
}

#sidebar.active{
    left:0;
}

#sidebar a{
    display:block;
    color:white;
    text-decoration:none;
    padding:20px 30px;
    font-size:1.5rem;
    font-weight:bold;
    letter-spacing:2px;
    transition:0.3s;
}

#sidebar a:hover{
    background:#0047ab;
}

/* HERO */

.hero{
    position:relative;
    height:100vh;
    background-image:url('https://images.unsplash.com/photo-1550745165-9bc0b252726f?q=80&w=1920&auto=format&fit=crop');
    background-size:cover;
    background-position:center;
    display:flex;
    align-items:center;
    justify-content:center;
}

.overlay{
    position:absolute;
    inset:0;
    background:rgba(0,0,0,0.15);
    transition:0.3s;
}

.hero-content{
    position:relative;
    z-index:5;
    text-align:center;
}

.hero-content h1{
    font-family:'Orbitron',sans-serif;
    font-size:6rem;
    letter-spacing:8px;
    text-shadow:
        0 0 10px #0047ab,
        0 0 20px #0047ab,
        0 0 40px #e60012;
}

.hero-content p{
    margin-top:20px;
    font-size:1.8rem;
    font-style:italic;
    font-weight:700;
}

/* SECTIONS */

section{
    padding:120px 8%;
}

h2{
    font-family:'Orbitron',sans-serif;
    font-size:3rem;
    margin-bottom:30px;
    color:#e60012;
}

p{
    font-size:1.3rem;
    font-style:italic;
    font-weight:700;
    line-height:1.6;
}

/* STORE */

.store-card{
    display:flex;
    gap:40px;
    align-items:center;
    background:rgba(255,255,255,0.05);
    border:2px solid #0047ab;
    border-radius:25px;
    overflow:hidden;
    margin-bottom:50px;
}

.store-card img{
    width:50%;
    height:400px;
    object-fit:cover;
}

.store-info{
    padding:40px;
}

.contact-grid{
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(260px,1fr));
    gap:30px;
}

.info-box{
    padding:40px;
    border-radius:20px;
    background:rgba(255,255,255,0.05);
    border:2px solid #e60012;
    transition:0.3s;
}

.info-box:hover{
    transform:translateY(-10px);
    box-shadow:0 0 25px rgba(230,0,18,0.5);
}

/* GAME GRID */

.game-grid{
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(260px,1fr));
    gap:30px;
}

.game-card{
    background:rgba(255,255,255,0.05);
    border-radius:20px;
    overflow:hidden;
    transition:0.3s;
    border:2px solid transparent;
}

.game-card:hover{
    transform:scale(1.03);
    border-color:#0047ab;
    box-shadow:0 0 25px rgba(0,71,171,0.5);
}

.game-card img{
    width:100%;
    height:280px;
    object-fit:cover;
}

.game-card h3{
    padding:20px;
    font-family:'Orbitron',sans-serif;
}

/* FAQ */

.faq-box{
    margin-top:20px;
    border-radius:20px;
    overflow:hidden;
    border:2px solid #0047ab;
    background:rgba(255,255,255,0.04);
}

.faq-question{
    width:100%;
    background:none;
    border:none;
    color:white;
    padding:24px;
    text-align:left;
    font-size:1.5rem;
    font-family:'Orbitron',sans-serif;
    cursor:pointer;
}

.faq-answer{
    max-height:0;
    overflow:hidden;
    transition:max-height 0.4s ease;
    padding:0 24px;
}

.faq-box.active .faq-answer{
    max-height:200px;
    padding-bottom:24px;
}

/* RESPONSIVE */

@media(max-width:900px){

    .hero-content h1{
        font-size:3rem;
    }

    .store-card{
        flex-direction:column;
    }

    .store-card img{
        width:100%;
    }

}

</style>
</head>

<body>

<!-- LOADER -->

<div id="loader">
    <div class="controller">🎮</div>
</div>

<!-- MENU -->

<div class="menu-button" onclick="toggleMenu()">
    <span></span>
    <span></span>
    <span></span>
</div>

<!-- SIDEBAR -->

<div id="sidebar">
    <a href="#home">Home</a>
    <a href="#recent">Recently Added</a>
    <a href="#about">About Us</a>
    <a href="#qa">Q&A</a>
</div>

<!-- HERO -->

<section class="hero" id="home">

    <div class="overlay"></div>

    <div class="hero-content">
        <h1>CLASSIC REPLAY</h1>
        <p>Retro Games. Modern Energy.</p>
    </div>

</section>

<!-- STORE SECTION -->

<section>

    <div class="store-card">

        <img src="https://images.unsplash.com/photo-1511512578047-dfb367046420?q=80&w=1200&auto=format&fit=crop">

        <div class="store-info">

            <h2>OUR STORE</h2>

            <p>
                Add pictures of your game store here.
            </p>

        </div>

    </div>

    <div class="contact-grid">

        <div class="info-box">
            <h2>PHONE</h2>
            <p>(000) 000-0000</p>
        </div>

        <div class="info-box">
            <h2>LOCATION</h2>
            <p>Your City, State</p>
        </div>

    </div>

</section>

<!-- RECENTLY ADDED -->

<section id="recent">

    <h2>RECENTLY ADDED</h2>

    <div class="game-grid">

        <div class="game-card">
            <img src="https://images.unsplash.com/photo-1542751110-97427bbecf20?q=80&w=1200&auto=format&fit=crop">
            <h3>Game Title</h3>
        </div>

        <div class="game-card">
            <img src="https://images.unsplash.com/photo-1493711662062-fa541adb3fc8?q=80&w=1200&auto=format&fit=crop">
            <h3>Game Title</h3>
        </div>

        <div class="game-card">
            <img src="https://images.unsplash.com/photo-1511882150382-421056c89033?q=80&w=1200&auto=format&fit=crop">
            <h3>Game Title</h3>
        </div>

    </div>

</section>

<!-- ABOUT -->

<section id="about">

    <h2>ABOUT US</h2>

    <p>
        Add your business story here. Talk about retro games,
        consoles, repairs, collecting, tournaments, or anything else.
    </p>

</section>

<!-- FAQ -->

<section id="qa">

    <h2>Q&A</h2>

    <div class="faq-box">
        <button class="faq-question">
            Do you buy retro games?
        </button>

        <div class="faq-answer">
            <p>Yes! We buy games, consoles, and accessories.</p>
        </div>
    </div>

    <div class="faq-box">
        <button class="faq-question">
            Do you repair consoles?
        </button>

        <div class="faq-answer">
            <p>Add your answer here.</p>
        </div>
    </div>

    <div class="faq-box">
        <button class="faq-question">
            Can I trade games?
        </button>

        <div class="faq-answer">
            <p>Add your answer here.</p>
        </div>
    </div>

</section>

<script>

/* SIDEBAR */

function toggleMenu(){
    document.getElementById("sidebar").classList.toggle("active");
}

/* HERO SCROLL EFFECT */

window.addEventListener("scroll",()=>{

    const hero=document.querySelector(".hero");
    const overlay=document.querySelector(".overlay");

    let scroll=window.scrollY;

    hero.style.opacity=1-scroll/700;

    overlay.style.background=`rgba(0,0,0,${scroll/500})`;

});

/* FAQ */

const faqBoxes=document.querySelectorAll(".faq-box");

faqBoxes.forEach(box=>{

    box.addEventListener("click",()=>{

        box.classList.toggle("active");

    });

});

</script>

</body>
</html>

"""

@app.route("/")
def home():
    return render_template_string(html)

if __name__ == "__main__":
    app.run(debug=True)