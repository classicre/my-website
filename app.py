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
    background:white;
    color:#0047ab;
    overflow-x:hidden;
    font-family:'Barlow Condensed',sans-serif;
}

/* LOADER */

#loader{
    position:fixed;
    inset:0;
    background:white;
    display:flex;
    justify-content:center;
    align-items:center;
    z-index:9999;
    animation:fadeOut 1s forwards;
    animation-delay:3s;
}

.controller{
    font-size:6rem;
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
    z-index:3000;
    cursor:pointer;
    display:flex;
    flex-direction:column;
    gap:6px;
}

.menu-button span{
    width:34px;
    height:4px;
    background:#e60012;
    border-radius:20px;
}

/* SIDEBAR */

#sidebar{
    position:fixed;
    top:0;
    left:-260px;
    width:250px;
    height:100vh;
    background:#ffffffee;
    backdrop-filter:blur(12px);
    padding-top:120px;
    transition:0.4s ease;
    z-index:2500;
    border-right:4px solid #e60012;
}

#sidebar.active{
    left:0;
}

#sidebar a{
    display:block;
    padding:22px 30px;
    text-decoration:none;
    color:#0047ab;
    font-size:1.5rem;
    font-weight:bold;
    transition:0.3s;
}

#sidebar a:hover{
    background:#e60012;
    color:white;
}

/* HERO */

.hero{
    position:relative;
    height:100vh;

    /* PUT YOUR IMAGE INSIDE /static/home-banner.jpg */
    background-image:url('/static/home-banner.jpg');

    background-size:cover;
    background-position:center;
    background-attachment:fixed;

    display:flex;
    justify-content:center;
    align-items:center;
}

.overlay{
    position:absolute;
    inset:0;
    background:rgba(255,255,255,0.15);
    transition:0.3s;
}

.hero-content{
    position:relative;
    z-index:10;
    text-align:center;
    padding:20px;
}

.hero-content h1{
    font-family:'Orbitron',sans-serif;
    font-size:6rem;
    color:white;
    letter-spacing:8px;

    text-shadow:
        0 0 10px #0047ab,
        0 0 20px #0047ab,
        0 0 40px #e60012;
}

.hero-content p{
    margin-top:20px;
    color:white;
    font-size:1.6rem;
    font-style:italic;
    font-weight:700;

    -webkit-text-stroke: 2px black;
}

/* SECTIONS */

section{
    padding:100px 8%;
}

h2{
    font-family:'Orbitron',sans-serif;
    font-size:3rem;
    color:#0047ab;
    margin-bottom:30px;
}

h3{
    font-family:'Orbitron',sans-serif;
    color:#0047ab;
    margin-bottom:10px;
    font-size:1.3rem;
}

p{
    font-size:1.2rem;
    font-style:italic;
    font-weight:700;
    line-height:1.7;
}

/* STORE */

.store-card{
    display:flex;
    gap:40px;
    align-items:center;
    background:white;
    border:4px solid #e60012;
    border-radius:25px;
    overflow:hidden;
    margin-bottom:50px;
    box-shadow:0 10px 30px rgba(0,0,0,0.1);
}

.store-card img{
    width:50%;
    height:520px;
    object-fit:cover;
}

.store-info{
    padding:40px;
}

.business-info{
    margin-top:30px;
    display:flex;
    flex-direction:column;
    gap:25px;
}

/* CONTACT */

.contact-grid{
    display:grid;
    grid-template-columns:repeat(auto-fit,minmax(250px,1fr));
    gap:30px;
}

.info-box{
    background:white;
    border:4px solid #e60012;
    border-radius:25px;
    padding:40px;
    transition:0.3s;
    box-shadow:0 8px 25px rgba(0,0,0,0.08);
}

.info-box:hover{
    transform:translateY(-8px);
}

/* SOCIALS */

.socials{
    display:flex;
    gap:40px;
    flex-wrap:wrap;
    margin-top:30px;
}

.social-wrapper{
    display:flex;
    flex-direction:column;
    align-items:center;
    gap:15px;
}

.social-card{
    width:140px;
    height:140px;
    background:#e60012;
    border-radius:25px;

    display:flex;
    justify-content:center;
    align-items:center;

    transition:0.3s;

    box-shadow:0 10px 25px rgba(0,0,0,0.12);
}

.social-card:hover{
    transform:scale(1.08);
}

.social-card a{
    text-decoration:none;
    color:white;
    font-size:5rem;
    font-family:'Orbitron',sans-serif;
}

.social-wrapper p{
    font-family:'Orbitron',sans-serif;
    color:#0047ab;
    text-align:center;
}

/* FAQ */

.faq-box{
    margin-top:20px;
    border-radius:20px;
    overflow:hidden;
    border:4px solid #e60012;
    background:white;
}

.faq-question{
    width:100%;
    background:none;
    border:none;
    padding:24px;
    text-align:left;
    cursor:pointer;

    font-family:'Orbitron',sans-serif;
    color:#0047ab;
    font-size:1.4rem;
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

/* MOBILE */

@media(max-width:900px){

    .hero{
        background-attachment:scroll;
    }

    .hero-content h1{
        font-size:3rem;
        letter-spacing:3px;
    }

    .hero-content p{
        font-size:1.2rem;
    }

    .store-card{
        flex-direction:column;
    }

    .store-card img{
        width:100%;
        height:320px;
    }

    h2{
        font-size:2.2rem;
    }

    .socials{
        justify-content:center;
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
    <a href="#about">About Us</a>
    <a href="#social">Social Media</a>
    <a href="#qa">Q&A</a>

</div>

<!-- HERO -->

<section class="hero" id="home">

    <div class="overlay"></div>

    <div class="hero-content">

        <p>
             BUY • SELL • TRADE<br>
             VIDEO GAMES & TOYS
        </p>

    </div>

</section>

<!-- STORE -->

<section>

    <div class="store-card">

        <!-- STORE IMAGE -->

        <img src="/static/store-photo.jpg">

        <div class="store-info">

            <h2>OUR STORE</h2>

            <p>
                Add your own store photos here.
            </p>

            <!-- EMAIL + BUSINESS HOURS -->

            <div class="business-info">

                <div>

                    <h3>EMAIL</h3>

                    <p>
                        classicreplay@gmail.com
                    </p>

                </div>

                <div>

                    <h3>BUSINESS HOURS</h3>

                    <p>
                        Monday - Friday: 10AM - 8PM<br>
                        Saturday: 10AM - 6PM<br>
                        Sunday: Closed
                    </p>

                </div>

            </div>

        </div>

    </div>

    <!-- CONTACT -->

    <div class="contact-grid">

        <div class="info-box">

            <h2>PHONE #1</h2>

            <p>
                (412) 620-3217
            </p>

        </div>

        <div class="info-box">

            <h2>PHONE #2</h2>

            <p>
                (724) 612-0383
            </p>

        </div>

        <div class="info-box">

            <h2>LOCATION</h2>

            <p>
                932 5th Ave, Coraopolis, PA 15108
            </p>

        </div>

    </div>

</section>

<!-- ABOUT -->

<section id="about">

    <h2>ABOUT US</h2>

    <p>
        Hello! We are Classic Replay, a video game and toy store located in Coraopolis, Pennsylvania. We are passionate about all things gaming and toys, and we strive to provide our customers with the best selection and service possible. Whether you're looking to buy, sell, or trade, we are here to help you find what you need.
    </p>

</section>

<!-- SOCIAL MEDIA -->

<section id="social">

    <h2>SOCIAL MEDIA</h2>

    <div class="socials">

        <!-- INSTAGRAM -->

        <div class="social-wrapper">

            <div class="social-card">

                <a href="https://www.instagram.com/classicreplaypgh/" target="_blank">
                    ◎
                </a>

            </div>

            <p>
                Instagram<br>
                @classicreplaypgh
            </p>

        </div>

        <!-- FACEBOOK -->

        <div class="social-wrapper">

            <div class="social-card">

                <a href="https://www.facebook.com/classicreplaypgh/" target="_blank">
                    f
                </a>

            </div>

            <p>
                Facebook<br>
                @classicreplaypgh
            </p>

        </div>

    </div>

</section>

<!-- FAQ -->

<section id="qa">

    <h2>Q&A</h2>

    <div class="faq-box">

        <button class="faq-question">
            What do we buy?
        </button>

        <div class="faq-answer">

            <p>
                We buy games, consoles, accessories, and toys. We are always looking to expand our collection, so feel free to bring in your items for a free evaluation.
            </p>

        </div>

    </div>

    <div class="faq-box">

        <button class="faq-question">
            Do you repair consoles?
        </button>

        <div class="faq-answer">

            <p>
                Yes, but it depends on the issues. We are able to evaluate your video games, consoles, and accessories to determine if repairs are possible.

        </div>

    </div>

    <div class="faq-box">

        <button class="faq-question">
            Do you accept returns?
        </button>

        <div class="faq-answer">

            <p>
                Yes! we are willing to accept returns, customer satisfaction is our top priority. We want you to be happy with your purchase, so if you have any issues please reach out to us and we will do our best!
            </p>

        </div>

    </div>

</section>

<script>

/* SIDEBAR */

function toggleMenu(){

    document.getElementById("sidebar").classList.toggle("active");

}

/* HERO FADE */

window.addEventListener("scroll",()=>{

    const hero=document.querySelector(".hero");
    const overlay=document.querySelector(".overlay");

    let scroll=window.scrollY;

    hero.style.opacity=1-scroll/700;

    overlay.style.background=`rgba(255,255,255,${scroll/500})`;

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