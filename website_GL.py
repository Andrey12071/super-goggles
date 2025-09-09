from flask import Flask, render_template_string, request, redirect, url_for, session
from requests import session

app = Flask(__name__)
app.debug = True


@app.route('/')
def home():
    html_content = '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Главная</title>
    </head>

        <style>
        
        body {
            font-family: 'Poppins', sans-serif;
            margin: 0;
            padding: 0;
            background-color: #f0f4f8;
            color: #444;
            line-height: 1.6;
            {
                margin: 0;
                font-family: sans-serif;
              }
            
        .container {
                position: relative;
                width: 100%;
                height: 100vh;
                overflow: hidden;
              }
            
        .menu-trigger {
                position: absolute;
                top: 0;
                right: 0;
                width: 40px;
                height: 40px;
                background-color: #333;
                cursor: pointer;
                display: flex;
                justify-content: center;
                align-items: center;
                z-index: 10; 
              }
            
        .menu-trigger::before,
        .menu-trigger::after {
                content: '';
                position: absolute;
                width: 20px;
                height: 2px;
                background-color: white;
                transition: transform 0.3s ease;
        }
            
        .menu-trigger::before {
                transform: translateY(-6px);
        }
            
              .menu-trigger::after {
                transform: translateY(6px);  
              }
            
              .menu-trigger.active::before {
                transform: translateY(0) rotate(45deg);
              }
            
              .menu-trigger.active::after {
                transform: translateY(0) rotate(-45deg); 
              }
            
            
              .menu {
                position: fixed; 
                top: 0;
                right: -300px;
                width: 300px;
                height: 100%;
                background-color: #f0f0f0;
                padding: 20px;
                box-shadow: -5px 0 10px rgba(0, 0, 0, 0.2); /* Тень */
                transition: right 0.3s ease-in-out;
                z-index: 5; 
              }
            
              .menu.active {
                right: 0;
              }
            
              .menu ul {
                list-style: none;
                padding: 0;
                margin: 0;
              }
            
              .menu li {
                padding: 10px 0;
                border-bottom: 1px solid #ccc;
              }
            
              .menu a {
                text-decoration: none;
                color: #333;
                display: block;
              }
            
              .menu a:hover {
                color: #007bff;
              }
            
              .content {
                padding: 20px;
              }
            
        }
        
        a {
            color: #6c5ce7; 
            text-decoration: none;
            transition: color 0.3s ease;
        }
        
        a:hover {
            color: #4834d4;
        }
        
        .btn-primary {
            display: inline-block;
            padding: 12px 25px;
            background-color: #6c5ce7;
            color: white;
            border-radius: 30px;
            text-decoration: none;
            font-weight: 500;
            transition: background-color 0.3s ease;
        }
        
        .btn-primary:hover {
            background-color: #4834d4;
        }
        
        .site-header {
            background-color: #fff;
            padding: 20px;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
            position: relative;
            overflow: hidden; 
        }
        
        .site-nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .nav-logo a {
            font-size: 26px;
            font-weight: 600;
            color: #222;
        }
        
        .nav-links {
            list-style: none;
            padding: 0;
            margin: 0;
            display: flex;
        }
        
        .nav-links li {
            margin-left: 30px;
        }
        
        .nav-links li a {
            color: #555;
            font-weight: 500;
        }
        
        .burger-menu {
            display: none;
            flex-direction: column;
            cursor: pointer;
        }
        
        .burger-menu span {
            height: 2px;
            width: 25px;
            background-color: #333;
            margin-bottom: 5px;
            border-radius: 2px;
        }
        
        .hero-section {
            text-align: center;
            padding: 80px 20px;
        }
        
        .hero-section h1 {
            font-size: 3.5em;
            margin-bottom: 20px;
            font-weight: 700;
            color: #222;
        }
        
        .hero-section p {
            font-size: 1.2em;
            color: #666;
            margin-bottom: 40px;
        }
        
        .site-header::before {
            content: "";
            position: absolute;
            top: -100px;
            left: -100px;
            width: 300px;
            height: 300px;
            background-color: rgba(108, 92, 231, 0.1); 
            border-radius: 50%;
            z-index: 0; 
        }
        
        .featured-projects {
            padding: 60px 20px;
            background-color: #fff;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
            margin-bottom: 40px;
        }
        
        .featured-projects h2 {
            text-align: center;
            margin-bottom: 40px;
            font-size: 2.5em;
            font-weight: 600;
            color: #222;
        }
        
        .projects-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
            gap: 30px;
            padding: 0 20px;
        }
        
        .project-card {
            background-color: #f9f9f9;
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
            transition: transform 0.3s ease;
        }
        
        .project-card:hover {
            transform: translateY(-5px);
        }
        
        .project-card img {
            width: 100%;
            height: 220px;
            object-fit: cover;
        }
        
        .project-card h3 {
            padding: 20px;
            margin: 0;
            font-size: 1.3em;
            font-weight: 500;
            color: #333;
        }
        
        .project-card p {
            padding: 0 20px 20px;
            font-size: 1em;
            color: #555;
        }
        
        .latest-articles {
            padding: 30px 25px;
        }
        
        .latest-articles h2 {
            text-align: center;
            margin-bottom: 30px;
            font-size: 2.5em;
            font-weight: 600;
            color: #222;
        }
        
        .articles-list {
            display: flex;
            flex-direction: column;
            gap: 20px;
            padding: 0 20px;
        }
        
        .article-item {
            background-color: #fff;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
            transition: transform 0.3s ease;
        }
        
        .article-item:hover {
            transform: translateY(-3px);
        }
        
        .article-item h3 {
            margin: 0 0 10px;
            font-size: 1.2em;
            font-weight: 500;
            color: #333;
        }
        
        .article-item p {
            color: #555;
            font-size: 1em;
        }
        
        .site-footer {
            background-color: #333;
            color: #eee;
            text-align: center;
            padding: 30px;
        }
        

        @media (max-width: 768px) {
            .nav-links {
                display: none;
            }
        
            .burger-menu {
                display: flex;
            }
        
            .projects-grid {
                grid-template-columns: 1fr; 
            }
        }
        
        body {
            margin: 0;
            font-family: sans-serif;
        }

        .container {
            position: relative;
            min-height: 100vh; 
            display: flex;       
        }

        .content {
            flex: 1;           
            padding: 20px;
        }

        .menu-wrapper {
            position: relative;
            height: 100%;    
        }

        .menu-trigger {
            width: 40px;        
            height: 100%;     
            background-color: #333;
            color: white;  
            cursor: pointer;   
            display: flex;     
            flex-direction: column; 
            justify-content: center;
            align-items: center;  
            z-index: 2;      
        }

        .menu-trigger span {
            display: block;  
            width: 20px;    
            height: 2px;   
            background-color: white;
            margin: 3px 0;      
        }


        .menu {
            position: absolute;  
            top: 0;              
            right: -250px;  
            width: 250px; 
            height: 100%;     
            background-color: #f0f0f0;
            padding: 20px;       
            box-shadow: -2px 0 5px rgba(0, 0, 0, 0.2); 
            transition: right 0.3s ease-in-out; 
            z-index: 1;         
        }


        .menu ul {
            list-style: none; 
            padding: 0;        
            margin: 0;          
        }

        .menu li {
            padding: 10px 0;    
            border-bottom: 1px solid #ccc;
        }

        .menu a {
            text-decoration: none;
            color: #333;    
            display: block;     
        }

        .menu a:hover {
            color: #007bff;    
        }

   
        .menu-wrapper:hover .menu {
            right: 0;        
        }
        


        .fancy-button {
            display: inline-block;
            padding: 12px 24px;
            font-size: 16px;
            text-decoration: none;
            color: #fff;
            background-color: #4CAF50; 
            border: none;
            border-radius: 4px;
            cursor: pointer;
            transition: background-color 0.3s ease; 
            box-shadow: 0 2px 5px rgba(0, 0, 0, 0.2); 
        }

        .fancy-button:hover {
            background-color: #3e8e41; 
        }

        .fancy-button.rounded {
            border-radius: 25px;
        }
        



        
        
        </style>

        
        <!DOCTYPE html>
        <html lang="ru">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Молодежный сайт (Минимализм)</title>

        </head>
        <body>
        
            <div class="menu-wrapper">
                <div class="menu-trigger">
                    <span></span>
                    <span></span>
                    <span></span>
                </div>
        
                <nav class="menu">
                    <h2>Меню</h2>
                    <ul>
                        <li><a href="/">Главная</a></li>
                        <li><a href="/tg_bot">Наш тг бот</a></li>
                        <li><a href="/resh_EGE">Подготовка к ЕГЭ</a></li>
                        <li><a href="/isc_int">Искуственный интелект (ИИ)</a></li>
                        <li><a href="/test">Тест. Python testing</a></li>
                        
                    </ul>
                </nav>
            </div>
        

            <header class="site-header">
                <nav class="site-nav">
                    <div class="nav-logo">
                        <a href="#">Pandas</a>
                    </div> 
                </nav>
                
                <div class="hero-section">
                    <h1>Творим будущее вместе</h1>
                    <p>Современные решения для современного мира.</p>
                    <head>
                      <style type="text/css">
                        html {
                          scroll-behavior: smooth;
                        }
                      </style>
                    </head>
                    <body id="body">
                      <a href="#foo" class="fancy-button rounded">Начать</a>
                     <div id="foo"></div>
                    </body>
                </div>
            </header>
        
            <section class="latest-articles">
                <h2>Чем полезен наш сайт</h2>
                <div class="projects-grid">
                    <article class="project-card">
                        <img src="https://avatars.dzeninfra.ru/get-zen_doc/271828/pub_669bc02d7278b41f76397c0c_669bc91e1d916f2f18cfdec7/scale_1200" alt="Тема 1">
                        <h3>Изучение языков программирования</h3>
                        <p>Мы позволяем пользователям изучать языки программирования с помощью нашего Telegram бота, который называется "Developer bot".</p>
                    </article>
        
                    <article class="project-card">
                        <img src="https://smolmetod2017.admin-smolensk.ru/files/289/gallery/detail/2018_1605538145.png" alt="Тема 2">
                        <h3>Подготовка к ЕГЭ по информатике</h3>
                        <p>Во вкладке "Подготовка к ЕГЭ" есть 12 вариантов, которые пользователь может прорешать и узнать свои результаты.
                        А также есть сборник заданий по типам и по темам.</p>
                    </article>
        
                    <article class="project-card">
                        <img src="https://mmamos.ru/wp-content/uploads/2024/04/freepik-export-20240520205901t386.jpeg" alt="Тема 3">
                        <h3>Искусственный интеллект для обучения</h3>
                        <p>Искусственный интеллект, который будет помогать людям с домашним заданием, с экзаменами и с многим другим, также скоро будет добавлен на наш сайт.</p>
                    </article>
                </div>
            </section>
        
            <section class="latest-articles">
                <h2>Последние статьи</h2>
                <div class="articles-list">
                    <article class="article-item">
                        <h3>Статья 1</h3>
                        <p>Языки программирования служат мостом между человеческими идеями и возможностями компьютеров. Они позволяют нам выражать наши желания
                        в форме инструкций, которые компьютеры могут понимать и выполнять. Они - ключевой инструмент в современном мире, от которого зависит
                        огромное количество технологий, которые мы используем каждый день.</p>
                    </article>
                    <article class="article-item">
                        <h3>Статья 2</h3>
                        <p>ЕГЭ, или Единый государственный экзамен, – это форма государственной итоговой аттестации (ГИА) для выпускников 11 классов в России.
                        Это стандартизированный экзамен, который проводится по обязательным (русский язык и математика) и выбранным предметам. Простыми словами, ЕГЭ – это
                        выпускной экзамен из школы, результаты которого одновременно являются вступительными экзаменами в большинство вузов. Это попытка создать единую
                        и объективную систему оценки знаний выпускников школ по всей стране.</p>
                    </article>
                    <article class="article-item">
                        <h3>Статья 3</h3>
                        <p>Искусственный интеллект (ИИ) нужен для решения широкого спектра задач, которые традиционно требовали человеческого интеллекта.
                        В целом, ИИ нацелен на автоматизацию, оптимизацию и расширение возможностей человеческого интеллекта. Таким образом, ИИ – это мощный инструмент,
                        который может быть использован для решения широкого круга задач и улучшения жизни людей. Однако, важно помнить о потенциальных рисках и этических
                        проблемах, связанных с развитием и применением ИИ, и принимать меры для их минимизации.</p>
                    </article>
                </div>
            </section>
        
            <footer class="site-footer">
                <p>&copy; 2025 Pandas Site.</p>
            </footer>
        
 
        
        </body>
        </html>
    '''
    return render_template_string(html_content)


@app.route("/test")
def test():

    html_content = '''

        
        <!DOCTYPE html>
        <html lang="ru">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Тест на Python</title>
        </head>
        
        <style>
        
            body {
            font-family: 'Poppins', sans-serif;
            margin: 0;
            padding: 0;
            background-color: #f0f4f8;
            color: #444;
            line-height: 1.6;
            {
                margin: 0;
                font-family: sans-serif;
              }
            
        .container {
                position: relative;
                width: 100%;
                height: 100vh;
                overflow: hidden;
              }
            
        .menu-trigger {
                position: absolute;
                top: 0;
                right: 0;
                width: 40px;
                height: 40px;
                background-color: #333;
                cursor: pointer;
                display: flex;
                justify-content: center;
                align-items: center;
                z-index: 10; 
              }
            
        .menu-trigger::before,
        .menu-trigger::after {
                content: '';
                position: absolute;
                width: 20px;
                height: 2px;
                background-color: white;
                transition: transform 0.3s ease;
        }
            
        .menu-trigger::before {
                transform: translateY(-6px);
        }
            
              .menu-trigger::after {
                transform: translateY(6px);  
              }
            
              .menu-trigger.active::before {
                transform: translateY(0) rotate(45deg);
              }
            
              .menu-trigger.active::after {
                transform: translateY(0) rotate(-45deg); 
              }
            
            
              .menu {
                position: fixed; 
                top: 0;
                right: -300px;
                width: 300px;
                height: 100%;
                background-color: #f0f0f0;
                padding: 20px;
                box-shadow: -5px 0 10px rgba(0, 0, 0, 0.2); /* Тень */
                transition: right 0.3s ease-in-out;
                z-index: 5; 
              }
            
              .menu.active {
                right: 0;
              }
            
              .menu ul {
                list-style: none;
                padding: 0;
                margin: 0;
              }
            
              .menu li {
                padding: 10px 0;
                border-bottom: 1px solid #ccc;
              }
            
              .menu a {
                text-decoration: none;
                color: #333;
                display: block;
              }
            
              .menu a:hover {
                color: #007bff;
              }
            
              .content {
                padding: 20px;
              }
            
        }
        
        a {
            color: #6c5ce7; 
            text-decoration: none;
            transition: color 0.3s ease;
        }
        
        a:hover {
            color: #4834d4;
        }
        
        .btn-primary {
            display: inline-block;
            padding: 12px 25px;
            background-color: #6c5ce7;
            color: white;
            border-radius: 30px;
            text-decoration: none;
            font-weight: 500;
            transition: background-color 0.3s ease;
        }
        
        .btn-primary:hover {
            background-color: #4834d4;
        }
        
        .site-header {
            background-color: #fff;
            padding: 20px;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
            position: relative;
            overflow: hidden; 
        }
        
        .site-nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }
        
        .nav-logo a {
            font-size: 26px;
            font-weight: 600;
            color: #222;
        }
        
        .nav-links {
            list-style: none;
            padding: 0;
            margin: 0;
            display: flex;
        }
        
        .nav-links li {
            margin-left: 30px;
        }
        
        .nav-links li a {
            color: #555;
            font-weight: 500;
        }
        
        .burger-menu {
            display: none;
            flex-direction: column;
            cursor: pointer;
        }
        
        .burger-menu span {
            height: 2px;
            width: 25px;
            background-color: #333;
            margin-bottom: 5px;
            border-radius: 2px;
        }
        
        .hero-section {
            text-align: center;
            padding: 80px 20px;
        }
        
        .hero-section h1 {
            font-size: 2.5em;
            margin-bottom: 20px;
            font-weight: 700;
            color: #222;
        }
        
        .hero-section p {
            font-size: 1.2em;
            color: #666;
            margin-bottom: 40px;
        }
        
        .site-header::before {
            content: "";
            position: absolute;
            top: -100px;
            left: -100px;
            width: 300px;
            height: 300px;
            background-color: rgba(108, 92, 231, 0.1); 
            border-radius: 50%;
            z-index: 0; 
        }
        
        .featured-projects {
            padding: 60px 20px;
            background-color: #fff;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
            margin-bottom: 40px;
        }
        
        .featured-projects h2 {
            text-align: center;
            margin-bottom: 40px;
            font-size: 2.5em;
            font-weight: 600;
            color: #222;
        }
        
        .projects-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
            gap: 30px;
            padding: 0 20px;
        }
        
        .project-card {
            background-color: #f9f9f9;
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
            transition: transform 0.3s ease;
        }
        
        .project-card:hover {
            transform: translateY(-5px);
        }
        
        .project-card img {
            width: 100%;
            height: 220px;
            object-fit: cover;
        }
        
        .project-card h3 {
            padding: 20px;
            margin: 0;
            font-size: 1.3em;
            font-weight: 500;
            color: #333;
        }
        
        .project-card p {
            padding: 0 20px 20px;
            font-size: 1em;
            color: #555;
        }
        
        .latest-articles {
            padding: 30px 25px;
        }
        
        .latest-articles h2 {
            text-align: center;
            margin-bottom: 30px;
            font-size: 2.5em;
            font-weight: 600;
            color: #222;
        }
        
        .articles-list {
            display: flex;
            flex-direction: column;
            gap: 20px;
            padding: 0 20px;
        }
        
        .article-item {
            background-color: #fff;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
            transition: transform 0.3s ease;
        }
        
        .article-item:hover {
            transform: translateY(-3px);
        }
        
        .article-item h3 {
            margin: 0 0 10px;
            font-size: 1.2em;
            font-weight: 500;
            color: #333;
        }
        
        .article-item p {
            color: #555;
            font-size: 1em;
        }
        
        .site-footer {
            background-color: #333;
            color: #eee;
            text-align: center;
            padding: 30px;
        }
        

        @media (max-width: 768px) {
            .nav-links {
                display: none;
            }
        
            .burger-menu {
                display: flex;
            }
        
            .projects-grid {
                grid-template-columns: 1fr; 
            }
        }
        
        body {
            margin: 0;
            font-family: sans-serif;
        }

        .container {
            position: relative;
            min-height: 100vh; 
            display: flex;       
        }

        .content {
            flex: 1;           
            padding: 20px;
        }

        .menu-wrapper {
            position: relative;
            height: 100%;    
        }

        .menu-trigger {
            width: 40px;        
            height: 100%;     
            background-color: #333;
            color: white;  
            cursor: pointer;   
            display: flex;     
            flex-direction: column; 
            justify-content: center;
            align-items: center;  
            z-index: 2;      
        }

        .menu-trigger span {
            display: block;  
            width: 20px;    
            height: 2px;   
            background-color: white;
            margin: 3px 0;      
        }


        .menu {
            position: absolute;  
            top: 0;              
            right: -250px;  
            width: 250px; 
            height: 100%;     
            background-color: #f0f0f0;
            padding: 20px;       
            box-shadow: -2px 0 5px rgba(0, 0, 0, 0.2); 
            transition: right 0.3s ease-in-out; 
            z-index: 1;         
        }


        .menu ul {
            list-style: none; 
            padding: 0;        
            margin: 0;          
        }

        .menu li {
            padding: 10px 0;    
            border-bottom: 1px solid #ccc;
        }

        .menu a {
            text-decoration: none;
            color: #333;    
            display: block;     
        }

        .menu a:hover {
            color: #007bff;    
        }

   
        .menu-wrapper:hover .menu {
            right: 0;        
        }
        


        .fancy-button {
            display: inline-block;
            padding: 12px 24px;
            font-size: 16px;
            text-decoration: none;
            color: #fff;
            background-color: #4CAF50; 
            border: none;
            border-radius: 4px;
            cursor: pointer;
            transition: background-color 0.3s ease; 
            box-shadow: 0 2px 5px rgba(0, 0, 0, 0.2); 
        }

        .fancy-button:hover {
            background-color: #3e8e41; 
        }

        .fancy-button.rounded {
            border-radius: 25px;
        }
        
        body {
            font-family: Arial, sans-serif;
            }
            
        .question {
             margin-bottom: 20px;
            }
            
        .question p {
            font-weight: bold;
        }
        
        
            
        #result {
            padding: 10px;
            border: 1px solid #ccc;
            margin-top: 20px;
        }
    
        
            
        .container {
                max-width: 720px;
                margin: 2rem auto;
                padding: 0 1rem;
            }
            
        .attraction {
                background: #fff;
                border-radius: 8px;
                margin-bottom: 0rem;
                overflow: hidden;
                box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                transition: transform 0.3s ease, box-shadow 0.3s ease;
            }
            
        #outer
            {
                width:100%;

            }
            
        .flex-container {
          display: flex;
          flex-direction: column; 
          min-height: 100vh;
        }
        
            

            
    
        
        </style>
        
        
        
        <body>
        
            <div class="menu-wrapper">
                <div class="menu-trigger">
                    <span></span>
                    <span></span>
                    <span></span>
                </div>
        
                <nav class="menu">
                    <h2>Меню</h2>
                    <ul>
                        <li><a href="/">Главная</a></li>
                        <li><a href="/tg_bot">Наш тг бот</a></li>
                        <li><a href="/resh_EGE">Подготовка к ЕГЭ</a></li>
                        <li><a href="/isc_int">Искуственный интелект (ИИ)</a></li>
                        <li><a href="/test">Тест. Python testing</a></li>
                        
                    </ul>
                </nav>
            </div>
        

            <header class="site-header">
                <nav class="site-nav">
                    <div class="nav-logo">
                        <a href="#">Pandas</a>
                    </div> 
                </nav>
                
                <div class="hero-section">
                    <h1>Тест по языку программирования Python</h1>
                    <p>Проверь свои знания!</p>
                    <head>
                      <style type="text/css">
                        html {
                          scroll-behavior: smooth;
                        }
                      </style>
                    </head>
                    <body id="body">
                      <a href="#foo" class="fancy-button rounded">Начать тест</a>
                     <div id="foo"></div>
                    </body>
                </div>
            </header>
            
            <div class="flex-container">
                <div class="attraction" id="opred_infor">
                    <div class="question">
                            <p>&emsp;&emsp;1. Какая функция осуществляет вывод в консоль?</p>
                            <ul>
                                <input type="radio" id="q1a" name="q1" value="input"><label for="q1a">input</label><br>
                                <input type="radio" id="q1b" name="q1" value="print"><label for="q1b">print</label><br>
                                <input type="radio" id="q1c" name="q1" value="str"><label for="q1c">str</label>
                            </ul>
                        </div>
                        
                        <!-- Вопрос 2 -->
                        <div class="question">
                            <p>&emsp;&emsp;2. Как называется метод для добавления в список?</p>
                            <ul>
                                <input type="radio" id="q2a" name="q2" value="list"><label for="q2a">list</label><br>
                                <input type="radio" id="q2b" name="q2" value="href"><label for="q2b">href</label><br>
                                <input type="radio" id="q2c" name="q2" value="append"><label for="q2c">append</label>
                                
                            </ul>
                        </div>
                        
                        <!-- Вопрос 3 -->
                        <div class="question">
                            <p>&emsp;&emsp;3. Как называется функция в Python?</p>
                            <ul>
                                <input type="radio" id="q3a" name="q3" value="div"><label for="q3a">div</label><br>
                                <input type="radio" id="q3b" name="q3" value="int"><label for="q3b">int</label><br>
                                <input type="radio" id="q3c" name="q3" value="def"><label for="q3c">def</label>
                            </ul>
                        </div>
                        
                        <!-- Вопрос 4 -->
                        <div class="question">
                            <p>&emsp;&emsp;4. Выберите все условные операторы в Python?</p>
                            <ul>
                                <input type="radio" id="q4a" name="q4" value="if/else"><label for="q4a">if / else</label><br>
                                <input type="radio" id="q4b" name="q4" value="if/elif/else"><label for="q4b">if / elif / else</label><br>
                                <input type="radio" id="q4c" name="q4" value="if/elif"><label for="q4c">if / elif</label>
                            </ul>
                        </div>
                        
                        <div class="question">
                            <p>&emsp;&emsp;5. Что такое КОНКАТЕНАЦИЯ?</p>
                            <ul>
                                <input type="radio" id="q5a" name="q5" value="Соединения строк в одну"><label for="q5a">Соединения строк в одну</label><br>
                                <input type="radio" id="q5b" name="q5" value="Сложение чисел"><label for="q5b">Сложение чисел</label><br>
                                <input type="radio" id="q5c" name="q5" value="Нет такого слова"><label for="q5c">Нет такого слова</label>
                            </ul>
                        </div>
                        
                        <div class="question">
                            <p>&emsp;&emsp;6. Какие есть элементы словаря?</p>
                            <ul>
                                <input type="radio" id="q6a" name="q6" value="Ключ/символ"><label for="q6a">Ключ / символ</label><br>
                                <input type="radio" id="q6b" name="q6" value="Значение/число"><label for="q6b">Значение / число</label><br>
                                <input type="radio" id="q6c" name="q6" value="Ключ/значение"><label for="q6c">Ключ / значение</label>
                            </ul>
                        </div>
                        
                        <div class="question">
                            <p>&emsp;&emsp;7. Что выдаст код?<br>
                                &emsp;&emsp;name = "Алекс"<br>
                                &emsp;&emsp;print(f"Привет, {name}.")
                            </p>
                            <ul>
                                <input type="radio" id="q7a" name="q7" value="Привет, Алекс."><label for="q7a">Привет, Алекс.</label><br>
                                <input type="radio" id="q7b" name="q7" value="Привет, Алекс"><label for="q7b">Привет, Алекс</label><br>
                                <input type="radio" id="q7c" name="q7" value="Привет, {name}."><label for="q7c">Привет, {name}.</label>
                            </ul>
                        </div>
                        
                        <div class="question">
                            <p>&emsp;&emsp;8. С помощью какого метода сортируют список?</p>
                            <ul>
                                <input type="radio" id="q8a" name="q8" value="sortirpvka"><label for="q8a">sortirpvka</label><br>
                                <input type="radio" id="q8b" name="q8" value="sort/sorted"><label for="q8b">sort / sorted</label><br>
                                <input type="radio" id="q8c" name="q8" value="pop"><label for="q8c">pop</label>
                            </ul>
                        </div>
                        
                        <div class="question">
                            <p>&emsp;&emsp;9. Как называется библиотека для рандомных значений?</p>
                            <ul>
                                <input type="radio" id="q9a" name="q9" value="rand"><label for="q9a">rand</label><br>
                                <input type="radio" id="q9b" name="q9" value="tirtle"><label for="q9b">tirtle</label><br>
                                <input type="radio" id="q9c" name="q9" value="random"><label for="q9c">random</label>
                            </ul>
                        </div>
                        
                        <div class="question">
                            <p>&emsp;&emsp;10. Массивы и списки одно и тоже?</p>
                            <ul>
                                <input type="radio" id="q10a" name="q10" value="да"><label for="q10a">Да</label><br>
                                <input type="radio" id="q10b" name="q10" value="нет"><label for="q10b">Нет</label><br>
                                <input type="radio" id="q10c" name="q10" value="не знаю"><label for="q10c">Не знаю</label>
                            </ul>
                        </div>
                    
                        <!-- Результат -->
                        <div id="result"></div>
                        <button onclick="checkAnswers()">Проверить ответы</button>
                        
                        <script>
                            function checkAnswers() {
                            const resultElement = document.getElementById('result');
                            
                            let correctAnswers = 0;
                            
                            if (document.querySelector('input[name="q1"]:checked').value === 'print') {
                                correctAnswers++;
                            }
                            
                            if (document.querySelector('input[name="q2"]:checked').value === 'append') {
                                correctAnswers++;
                            }
                            
                            if (document.querySelector('input[name="q3"]:checked').value === 'def') {
                                correctAnswers++;
                            }
                            
                            if (document.querySelector('input[name="q4"]:checked').value === 'if/elif/else') {
                                correctAnswers++;
                            }
                            
                            if (document.querySelector('input[name="q5"]:checked').value === 'Соединения строк в одну') {
                                correctAnswers++;
                            }
                            
                            if (document.querySelector('input[name="q6"]:checked').value === 'Ключ/значение') {
                                correctAnswers++;
                            }
                            
                            if (document.querySelector('input[name="q7"]:checked').value === 'Привет, Алекс.') {
                                correctAnswers++;
                            }
                            
                            if (document.querySelector('input[name="q8"]:checked').value === 'sort/sorted') {
                                correctAnswers++;
                            }
                            
                            if (document.querySelector('input[name="q9"]:checked').value === 'random') {
                                correctAnswers++;
                            }
                            
                            if (document.querySelector('input[name="q10"]:checked').value === 'да') {
                                correctAnswers++;
                            }
                            
                            
                            // Выводим результат
                            resultElement.innerText = `Правильных ответов: ${correctAnswers} из 10`;
                
                        }      
                        </script>
                    </div>
                </div>
            
            
            
        </body>
        </html>  
    '''

    return render_template_string(html_content)




@app.route('/isc_int')
def isc_int():
    html_content = '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>ИИ</title>
    </head>

        <style>

        body {
            font-family: 'Poppins', sans-serif;
            margin: 0;
            padding: 0;
            background-color: #f0f4f8;
            color: #444;
            line-height: 1.6;
            {
                margin: 0;
                font-family: sans-serif;
              }

        .container {
                position: relative;
                width: 100%;
                height: 100vh;
                overflow: hidden;
              }

        .menu-trigger {
                position: absolute;
                top: 0;
                right: 0;
                width: 40px;
                height: 40px;
                background-color: #333;
                cursor: pointer;
                display: flex;
                justify-content: center;
                align-items: center;
                z-index: 10; 
              }

        .menu-trigger::before,
        .menu-trigger::after {
                content: '';
                position: absolute;
                width: 20px;
                height: 2px;
                background-color: white;
                transition: transform 0.3s ease;
        }

        .menu-trigger::before {
                transform: translateY(-6px);
        }

              .menu-trigger::after {
                transform: translateY(6px);  
              }

              .menu-trigger.active::before {
                transform: translateY(0) rotate(45deg);
              }

              .menu-trigger.active::after {
                transform: translateY(0) rotate(-45deg); 
              }


              .menu {
                position: fixed; 
                top: 0;
                right: -300px;
                width: 300px;
                height: 100%;
                background-color: #f0f0f0;
                padding: 20px;
                box-shadow: -5px 0 10px rgba(0, 0, 0, 0.2); /* Тень */
                transition: right 0.3s ease-in-out;
                z-index: 5; 
              }

              .menu.active {
                right: 0;
              }

              .menu ul {
                list-style: none;
                padding: 0;
                margin: 0;
              }

              .menu li {
                padding: 10px 0;
                border-bottom: 1px solid #ccc;
              }

              .menu a {
                text-decoration: none;
                color: #333;
                display: block;
              }

              .menu a:hover {
                color: #007bff;
              }

              .content {
                padding: 20px;
              }

        }

        a {
            color: #6c5ce7; 
            text-decoration: none;
            transition: color 0.3s ease;
        }

        a:hover {
            color: #4834d4;
        }

        .btn-primary {
            display: inline-block;
            padding: 12px 25px;
            background-color: #6c5ce7;
            color: white;
            border-radius: 30px;
            text-decoration: none;
            font-weight: 500;
            transition: background-color 0.3s ease;
        }

        .btn-primary:hover {
            background-color: #4834d4;
        }

        .site-header {
            background-color: #fff;
            padding: 20px;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
            position: relative;
            overflow: hidden; 
        }

        .site-nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .nav-logo a {
            font-size: 26px;
            font-weight: 600;
            color: #222;
        }

        .nav-links {
            list-style: none;
            padding: 0;
            margin: 0;
            display: flex;
        }

        .nav-links li {
            margin-left: 30px;
        }

        .nav-links li a {
            color: #555;
            font-weight: 500;
        }

        .burger-menu {
            display: none;
            flex-direction: column;
            cursor: pointer;
        }

        .burger-menu span {
            height: 2px;
            width: 25px;
            background-color: #333;
            margin-bottom: 5px;
            border-radius: 2px;
        }

        .hero-section {
            text-align: center;
            padding: 80px 20px;
        }

        .hero-section h1 {
            font-size: 2.5em;
            margin-bottom: 20px;
            font-weight: 700;
            color: #222;
        }

        .hero-section p {
            font-size: 1.2em;
            color: #666;
            margin-bottom: 40px;
        }

        .site-header::before {
            content: "";
            position: absolute;
            top: -100px;
            left: -100px;
            width: 300px;
            height: 300px;
            background-color: rgba(108, 92, 231, 0.1); 
            border-radius: 50%;
            z-index: 0; 
        }

        .featured-projects {
            padding: 60px 20px;
            background-color: #fff;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
            margin-bottom: 40px;
        }

        .featured-projects h2 {
            text-align: center;
            margin-bottom: 40px;
            font-size: 2.5em;
            font-weight: 600;
            color: #222;
        }

        .projects-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
            gap: 30px;
            padding: 0 20px;
        }

        .project-card {
            background-color: #f9f9f9;
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
            transition: transform 0.3s ease;
        }

        .project-card:hover {
            transform: translateY(-5px);
        }

        .project-card img {
            width: 100%;
            height: 220px;
            object-fit: cover;
        }

        .project-card h3 {
            padding: 20px;
            margin: 0;
            font-size: 1.3em;
            font-weight: 500;
            color: #333;
        }

        .project-card p {
            padding: 0 20px 20px;
            font-size: 1em;
            color: #555;
        }

        .latest-articles {
            padding: 30px 25px;
        }

        .latest-articles h2 {
            text-align: center;
            margin-bottom: 30px;
            font-size: 2.5em;
            font-weight: 600;
            color: #222;
        }

        .articles-list {
            display: flex;
            flex-direction: column;
            gap: 20px;
            padding: 0 20px;
        }

        .article-item {
            background-color: #fff;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
            transition: transform 0.3s ease;
        }

        .article-item:hover {
            transform: translateY(-3px);
        }

        .article-item h3 {
            margin: 0 0 10px;
            font-size: 1.2em;
            font-weight: 500;
            color: #333;
        }

        .article-item p {
            color: #555;
            font-size: 1em;
        }

        .site-footer {
            background-color: #333;
            color: #eee;
            text-align: center;
            padding: 30px;
        }


        @media (max-width: 768px) {
            .nav-links {
                display: none;
            }

            .burger-menu {
                display: flex;
            }

            .projects-grid {
                grid-template-columns: 1fr; 
            }
        }

        body {
            margin: 0;
            font-family: sans-serif;
        }

        .container {
            position: relative;
            min-height: 100vh; 
            display: flex;       
        }

        .content {
            flex: 1;           
            padding: 20px;
        }

        .menu-wrapper {
            position: relative;
            height: 100%;    
        }

        .menu-trigger {
            width: 40px;        
            height: 100%;     
            background-color: #333;
            color: white;  
            cursor: pointer;   
            display: flex;     
            flex-direction: column; 
            justify-content: center;
            align-items: center;  
            z-index: 2;      
        }

        .menu-trigger span {
            display: block;  
            width: 20px;    
            height: 2px;   
            background-color: white;
            margin: 3px 0;      
        }


        .menu {
            position: absolute;  
            top: 0;              
            right: -250px;  
            width: 250px; 
            height: 100%;     
            background-color: #f0f0f0;
            padding: 20px;       
            box-shadow: -2px 0 5px rgba(0, 0, 0, 0.2); 
            transition: right 0.3s ease-in-out; 
            z-index: 1;         
        }


        .menu ul {
            list-style: none; 
            padding: 0;        
            margin: 0;          
        }

        .menu li {
            padding: 10px 0;    
            border-bottom: 1px solid #ccc;
        }

        .menu a {
            text-decoration: none;
            color: #333;    
            display: block;     
        }

        .menu a:hover {
            color: #007bff;    
        }


        .menu-wrapper:hover .menu {
            right: 0;        
        }



        .fancy-button {
            display: inline-block;
            padding: 12px 24px;
            font-size: 16px;
            text-decoration: none;
            color: #fff;
            background-color: #4CAF50; 
            border: none;
            border-radius: 4px;
            cursor: pointer;
            transition: background-color 0.3s ease; 
            box-shadow: 0 2px 5px rgba(0, 0, 0, 0.2); 
        }

        .fancy-button:hover {
            background-color: #3e8e41; 
        }

        .fancy-button.rounded {
            border-radius: 25px;
        }






        </style>


        <!DOCTYPE html>
        <html lang="ru">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Искуственный интелект</title>

        </head>
        <body>

            <div class="menu-wrapper">
                <div class="menu-trigger">
                    <span></span>
                    <span></span>
                    <span></span>
                </div>

                <nav class="menu">
                    <h2>Меню</h2>
                    <ul>
                        <li><a href="/">Главная</a></li>
                        <li><a href="/tg_bot">Наш тг бот</a></li>
                        <li><a href="/resh_EGE">Подготовка к ЕГЭ</a></li>
                        <li><a href="/isc_int">Искуственный интелект (ИИ)</a></li>
                        <li><a href="/test">Тест. Python testing</a></li>
                        
                    </ul>
                </nav>
            </div>


            <header class="site-header">
                <nav class="site-nav">
                    <div class="nav-logo">
                        <a href="#">Pandas</a>
                    </div> 
                </nav>

                <div class="hero-section">
                    <h1>Искуственный интелект (ИИ)</h1>
                    <p>Современные технологии</p>
                    <head>
                      <style type="text/css">
                        html {
                          scroll-behavior: smooth;
                        }
                      </style>
                    </head>
                    <body id="body">
                      <a href="#foo" class="fancy-button rounded">Читать статью</a>
                     <div id="foo"></div>
                    </body>
                </div>
            </header>

            <section class="latest-articles">
                <div class="projects-grid">
                    <article class="project-card">
                        <img src="https://s3.objstor.cloud4u.com/unti-prod-people/file/presentation/project/v75t2u78rk.jpg" alt="Тема 1">
                        <h3>Что представляет собой искусственный интеллект</h3>
                        <p>Искусственный интеллект (ИИ) — это не инструмент или программа, а отдельное направление компьютерных наук. Специалисты по ИИ
                        разрабатывают системы, которые анализируют информацию и решают задачи аналогично тому, как это делает человек.<br><br>
                        Представим, что наш мозг — это огромная команда сотрудников, которые вместе работают над разными проектами.
                        Искусственный интеллект — это попытка создать такую же команду с помощью компьютеров и программ. Простой пример
                        ИИ — это шахматный компьютер, который может анализировать ситуацию на доске и делать ходы, основанные на определённых
                        правилах и тактиках. Он имитирует процесс мышления человека при игре в шахматы, но делает это с помощью алгоритмов и вычислений.
                        </p>
                    </article>

                    <article class="project-card">
                        <img src="https://avatars.mds.yandex.net/i?id=af960a49808bf06bb7fa0f5a235d21d5_l-5175093-images-thumbs&n=13" alt="Тема 2">
                        <h3>Нейросети и искусственный интеллект</h3>
                        <p>Иногда ИИ путают с нейросетью, но это справедливо только отчасти. Нейросети — это один из подходов к созданию ИИ, который вдохновлён
                        системой нейронов в мозге. Вместо того чтобы писать сложные алгоритмы для решения задач, нейросети обучаются на основе большого
                        количества данных и находят в них закономерности.<br><br>
                        Чтобы работать с нейросетями, не нужно быть учёным. Например, можно освоить профессию инженера машинного обучения. Он работает
                        с данными и создаёт на их основе алгоритмы машинного обучения, которые помогают решать прикладные задачи.
                        </p>
                    </article>

                </div>
            </section>

            <section class="latest-articles">
                <h2>Последние статьи</h2>
                <div class="articles-list">
                    <article class="article-item">
                        <h3>Сферы применения ИИ в современном мире</h3>
                        <p>1.   <b>Голосовые помощники.</b> Siri от Apple, Google Assistant, Alexa от Amazon и Алиса от Яндекса работают на основе ИИ и отвечают
                        на вопросы, делают напоминания, управляют устройствами.<br>
                        2.  <b>Рекомендательные системы.</b> Сервисы потокового видео, такие как Netflix и YouTube,
                        используют технологию искусственного интеллекта для анализа предпочтений пользователей
                        и рекомендаций фильмов или видео. Они учатся на основе предыдущих просмотров и отметок «нравится».<br>
                        3.	<b>Распознавание образов.</b> В смартфонах и некоторых фотоаппаратах есть функция автоматического распознавания лиц и объектов.
                        ИИ позволяет определить, кто и что находится на фотографии. Умная камера есть и в приложении Яндекса. Например, можно навести
                        её на предмет, и приложение найдет похожий товар в интернете.<br>
                        4.	<b>Автопилоты и автономные транспортные системы.</b> Искусственный интеллект применяется в авиации и автомобильной
                        индустрии для разработки автопилотов и систем автономного вождения. Он позволяет транспортным средствам анализировать
                        окружающую среду, принимать решения на основе полученной информации и безопасно перемещаться.<br>
                        5.	<b>Финансовые аналитические системы.</b> ИИ используется для анализа данных, прогнозирования трендов на рынке, определения рисков
                        и принятия решений по инвестициям. Он помогает улучшить эффективность и точность финансовых операций.<br>
                        6.	<b>Языковые переводчики.</b> Сервисы машинного перевода, такие как Google Translate, используют
                        ИИ для автоматического перевода текстов с одного языка на другой. Они обучаются на большом
                        количестве параллельных текстов и статистических моделях, чтобы предлагать качественные переводы.

                        </p>
                    </article>
                    <article class="article-item">
                        <h3>Принципы искусственного интеллекта</h3>
                        <p>1. <b>ИИ нужен доступ к большим объёмам данных для обучения, обработки и принятия решений.</b> Например, ИИ-ассистенты вроде Алисы
                        и Siri используют знания всего интернета для ответа на вопросы пользователей. Системы распознавания рукописного текста обучаются
                        на тысячах образцов текста.<br>
                        Чтобы понять, сколько данных нужно для обучения небольшой модели, применяют «правило 10 раз». Это значит,
                        что объём входных данных (примеров) должен в 10 раз превышать количество параметров или степеней свободы,
                        которыми обладает модель. Допустим, наш алгоритм отличает изображения кошек от изображений сов на основе
                        1000 параметров. Значит, нам потребуется 10 000 изображений для обучения модели.<br><br>
                        2. <b>Вычислительная мощность.</b> Представим, что мы учим нейронную сеть распознавать изображения. Более мощные вычислительные
                        системы позволяют обрабатывать большое количество изображений и ускоряют процесс обучения.<br><br>
                        3. <b>Алгоритмы и модели машинного обучения.</b> Например, использование глубоких нейронных сетей вместо более
                        простых алгоритмов может улучшить точность предсказания искусственного интеллекта в задачах распознавания изображений или речи.<br><br>
                        4. <b>ИИ должен адаптироваться к новым условиям и требованиям.</b> Например, если искусственный интеллект используется для управления автономным
                        автомобилем, он должен быть способен адаптироваться к изменяющимся дорожным условиям и улучшать свою работу с течением времени.
                        Водитель также должен иметь возможность контролировать работу ИИ. 

                        </p>
                    </article>
                </div>
            </section>
            
            <section class="latest-articles">
                <div class="projects-grid">
                    <article class="project-card">
                        <img src="https://avatars.dzeninfra.ru/get-zen_doc/5327700/pub_6339bb7606655440f3d4a988_6339bb92334727708fa8ae75/scale_1200" alt="Тема 1">
                        <h3>Список топ-3 систем искусственного интеллекта в 2025 году</h3>
                        <p>
                            <b>OpenAI</b><br>
                            Одно из детищ импозантного предпринимателя Илона Маска. Хотя он и не единственный создатель.
                            Самые известный продукт компании — алгоритм GPT. Его обучили обрабатывать тексты и создавать свои на их основе.
                            Не только художественного содержания, но и технического.<br><br>
                            <b>DeepMind</b><br>
                            Компания принадлежит Google. Ее известный проект – AlphaGo, который затем переродился в AlphaZero. AlphaGo обучилась
                            играть в сложную вариацию азиатских шахмат «го» и смогла выиграть у лучших игроков. Следующее поколение нейросети
                            обучилось и другим играм. Казалось бы, ну играет себе и пусть! Как это сделает мир лучше? Но в данном случае игра — лишь материал.
                            Образец сложной системы с множеством вариантов ходов и решений. Суть в том, чтобы научить машину принимать верные шаги,
                            а дальше можно применить этот опыт и в других отраслях.<br><br>
                            <b>IBM Watson</b><br>
                            Это суперкомпьютер компании IBM, который оснащен искусственным интеллектом. Суперкомпьютер — это не какое-то ярское
                            название техники. Приставка означает, что по мощности такая система в тысячи раз превосходит обычный ПК. Правда,
                            и места она занимает гораздо больше, чем рядовой ноутбук или системный блок. Это целая комната с процессорами.«Ватсону»
                            можно «скормить» любые прикладные задачи – в основном математического характера.
                        </p>
                    </article>

                    <article class="project-card">
                        <img src="https://www.shutterstock.com/image-photo/cloud-computing-hands-robot-human-260nw-2542748271.jpg" alt="Тема 2">
                        <h3>Отзыв эксперта об искусственном интеллекте</h3>
                        <p>
                            Отзывом об искусственном интеллекте делится Ника Матвеева, активный пользователь ИИ:<br><br>
                            «Я пользуюсь ИИ только в сфере дизайна – часто изображения нужно «доработать». Например, чтобы раньше дорисовать
                            какую-то часть тела человеку на фото, нужно было изучить «Иллюстратор», потратить не один час времени и вообще
                            иметь хоть какие-то минимальные навыки отрисовки. Сейчас достаточно открыть нейросеть и попросить ее это сделать – в считанные
                            секунды она доработает изображение так, как нужно (вообще нейросеть имеет проблемы с дорисовкой рук, стоп, пальцев, но с каждым
                            обновлением становится все лучше и лучше). Полезно ли это? Безусловно. Ведь речь не только о сокращении времени на подобные
                            задачи, но и в целом это расширение визуальных возможностей».<br><br> 
                            Самый популярный вопрос об Искуственном интелекте<br><br>
                            <b>Насколько реален сюжет фильмов «Терминатор», в которых рассказано о войне ИИ против человечества?</b><br><br>
                            Сегодняшний ИИ далек от уровня самосознания или автономности, которую мы видим в фильмах про «Терминатора». Современные
                            алгоритмы все еще ограничены конкретными задачами, для которых были обучены. Даже если технология продолжит развитие,
                            вопрос безопасности и этики останется главным. Разработчики и общество придают большое значение проблемам безопасности и
                            контроля таких систем. Уже есть исследования и научные работы на это счет. Так что фильмы типа «Терминатора» могут быть
                            захватывающими с точки зрения сюжета, но реальность менее драматична.
                        </p>
                    </article>

                </div>
            </section>
            

            <footer class="site-footer">
                <p>&copy; 2025 Pandas Site.</p>
            </footer>



        </body>
        </html>
    '''
    return render_template_string(html_content)





@app.route('/tg_bot')
def tg_bot():
    html_content = '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <title>Telegram bot</title>
    </head>

        <style>

        body {
            font-family: 'Poppins', sans-serif;
            margin: 0;
            padding: 0;
            background-color: #f0f4f8;
            color: #444;
            line-height: 1.6;
            {
                margin: 0;
                font-family: sans-serif;
              }

        .container {
                position: relative;
                width: 100%;
                height: 100vh;
                overflow: hidden;
              }

        .menu-trigger {
                position: absolute;
                top: 0;
                right: 0;
                width: 40px;
                height: 40px;
                background-color: #333;
                cursor: pointer;
                display: flex;
                justify-content: center;
                align-items: center;
                z-index: 10; 
              }

        .menu-trigger::before,
        .menu-trigger::after {
                content: '';
                position: absolute;
                width: 20px;
                height: 2px;
                background-color: white;
                transition: transform 0.3s ease;
        }

        .menu-trigger::before {
                transform: translateY(-6px);
        }

              .menu-trigger::after {
                transform: translateY(6px);  
              }

              .menu-trigger.active::before {
                transform: translateY(0) rotate(45deg);
              }

              .menu-trigger.active::after {
                transform: translateY(0) rotate(-45deg); 
              }


              .menu {
                position: fixed; 
                top: 0;
                right: -300px;
                width: 300px;
                height: 100%;
                background-color: #f0f0f0;
                padding: 20px;
                box-shadow: -5px 0 10px rgba(0, 0, 0, 0.2); /* Тень */
                transition: right 0.3s ease-in-out;
                z-index: 5; 
              }

              .menu.active {
                right: 0;
              }

              .menu ul {
                list-style: none;
                padding: 0;
                margin: 0;
              }

              .menu li {
                padding: 10px 0;
                border-bottom: 1px solid #ccc;
              }

              .menu a {
                text-decoration: none;
                color: #333;
                display: block;
              }

              .menu a:hover {
                color: #007bff;
              }

              .content {
                padding: 20px;
              }

        }

        a {
            color: #6c5ce7; 
            text-decoration: none;
            transition: color 0.3s ease;
        }

        a:hover {
            color: #4834d4;
        }

        .btn-primary {
            display: inline-block;
            padding: 12px 25px;
            background-color: #6c5ce7;
            color: white;
            border-radius: 30px;
            text-decoration: none;
            font-weight: 500;
            transition: background-color 0.3s ease;
        }

        .btn-primary:hover {
            background-color: #4834d4;
        }

        .site-header {
            background-color: #fff;
            padding: 20px;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
            position: relative;
            overflow: hidden; 
        }

        .site-nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
        }

        .nav-logo a {
            font-size: 26px;
            font-weight: 600;
            color: #222;
        }

        .nav-links {
            list-style: none;
            padding: 0;
            margin: 0;
            display: flex;
        }

        .nav-links li {
            margin-left: 30px;
        }

        .nav-links li a {
            color: #555;
            font-weight: 500;
        }

        .burger-menu {
            display: none;
            flex-direction: column;
            cursor: pointer;
        }

        .burger-menu span {
            height: 2px;
            width: 25px;
            background-color: #333;
            margin-bottom: 5px;
            border-radius: 2px;
        }

        .hero-section {
            text-align: center;
            padding: 80px 20px;
        }

        .hero-section h1 {
            font-size: 3.5em;
            margin-bottom: 20px;
            font-weight: 700;
            color: #222;
        }

        .hero-section p {
            font-size: 1.2em;
            color: #666;
            margin-bottom: 40px;
        }

        .site-header::before {
            content: "";
            position: absolute;
            top: -100px;
            left: -100px;
            width: 300px;
            height: 300px;
            background-color: rgba(108, 92, 231, 0.1); 
            border-radius: 50%;
            z-index: 0; 
        }

        .featured-projects {
            padding: 60px 20px;
            background-color: #fff;
            box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
            margin-bottom: 40px;
        }

        .featured-projects h2 {
            text-align: center;
            margin-bottom: 40px;
            font-size: 2.5em;
            font-weight: 600;
            color: #222;
        }

        .projects-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
            gap: 30px;
            padding: 0 20px;
        }

        .project-card {
            background-color: #f9f9f9;
            border-radius: 10px;
            overflow: hidden;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
            transition: transform 0.3s ease;
        }

        .project-card:hover {
            transform: translateY(-5px);
        }

        .project-card img {
            width: 100%;
            height: 220px;
            object-fit: cover;
        }

        .project-card h3 {
            padding: 20px;
            margin: 0;
            font-size: 1.3em;
            font-weight: 500;
            color: #333;
        }

        .project-card p {
            padding: 0 20px 20px;
            font-size: 1em;
            color: #555;
        }

        .latest-articles {
            padding: 30px 25px;
        }

        .latest-articles h2 {
            text-align: center;
            margin-bottom: 30px;
            font-size: 2.5em;
            font-weight: 600;
            color: #222;
        }

        .articles-list {
            display: flex;
            flex-direction: column;
            gap: 20px;
            padding: 0 20px;
        }

        .article-item {
            background-color: #fff;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
            transition: transform 0.3s ease;
        }

        .article-item:hover {
            transform: translateY(-3px);
        }

        .article-item h3 {
            margin: 0 0 10px;
            font-size: 1.2em;
            font-weight: 500;
            color: #333;
        }

        .article-item p {
            color: #555;
            font-size: 1em;
        }

        .site-footer {
            background-color: #333;
            color: #eee;
            text-align: center;
            padding: 30px;
        }


        @media (max-width: 768px) {
            .nav-links {
                display: none;
            }

            .burger-menu {
                display: flex;
            }

            .projects-grid {
                grid-template-columns: 1fr; 
            }
        }

        body {
            margin: 0;
            font-family: sans-serif;
        }

        .container {
            position: relative;
            min-height: 100vh; 
            display: flex;       
        }

        .content {
            flex: 1;           
            padding: 20px;
        }

        .menu-wrapper {
            position: relative;
            height: 100%;    
        }

        .menu-trigger {
            width: 40px;        
            height: 100%;     
            background-color: #333;
            color: white;  
            cursor: pointer;   
            display: flex;     
            flex-direction: column; 
            justify-content: center;
            align-items: center;  
            z-index: 2;      
        }

        .menu-trigger span {
            display: block;  
            width: 20px;    
            height: 2px;   
            background-color: white;
            margin: 3px 0;      
        }


        .menu {
            position: absolute;  
            top: 0;              
            right: -250px;  
            width: 250px; 
            height: 100%;     
            background-color: #f0f0f0;
            padding: 20px;       
            box-shadow: -2px 0 5px rgba(0, 0, 0, 0.2); 
            transition: right 0.3s ease-in-out; 
            z-index: 1;         
        }


        .menu ul {
            list-style: none; 
            padding: 0;        
            margin: 0;          
        }

        .menu li {
            padding: 10px 0;    
            border-bottom: 1px solid #ccc;
        }

        .menu a {
            text-decoration: none;
            color: #333;    
            display: block;     
        }

        .menu a:hover {
            color: #007bff;    
        }


        .menu-wrapper:hover .menu {
            right: 0;        
        }



        .fancy-button {
            display: inline-block;
            padding: 12px 24px;
            font-size: 16px;
            text-decoration: none;
            color: #fff;
            background-color: #4CAF50; 
            border: none;
            border-radius: 4px;
            cursor: pointer;
            transition: background-color 0.3s ease; 
            box-shadow: 0 2px 5px rgba(0, 0, 0, 0.2); 
        }

        .fancy-button:hover {
            background-color: #3e8e41; 
        }

        .fancy-button.rounded {
            border-radius: 25px;
        }






        </style>


        <!DOCTYPE html>
        <html lang="ru">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Telegram bot</title>

        </head>
        <body>

            <div class="menu-wrapper">
                <div class="menu-trigger">
                    <span></span>
                    <span></span>
                    <span></span>
                </div>

                <nav class="menu">
                    <h2>Меню</h2>
                    <ul>
                        <li><a href="/">Главная</a></li>
                        <li><a href="/">Наш тг бот</a></li>
                        <li><a href="/resh_EGE">Подготовка к ЕГЭ</a></li>
                        <li><a href="/isc_int">Искуственный интелект (ИИ)</a></li>
                        <li><a href="/test">Тест. Python testing</a></li>
                    </ul>
                </nav>
            </div>


            <header class="site-header">
                <nav class="site-nav">
                    <div class="nav-logo">
                        <a href="#">Pandas</a>
                    </div> 
                </nav>

                <div class="hero-section">
                    <h1>Telegram bot</h1>
                    <p>Developer bot</p>
                    <head>
                      <style type="text/css">
                        html {
                          scroll-behavior: smooth;
                        }
                      </style>
                    </head>
                    <body id="body">
                      <a href="#foo" class="fancy-button rounded">Читать</a>
                     <div id="foo"></div>
                    </body>
                </div>
            </header>

            <section class="latest-articles">
                <h2>Для чего нужен наш Телеграм бот</h2>
                <div class="projects-grid">
                    <article class="project-card">
                        <img src="https://ucarecdn.com/fe7965d0-cc6a-483d-806a-f6fc9381fde5/" alt="Тема 1">
                        <h3>Изучения языка программирования Python</h3>
                    </article>

                    <article class="project-card">
                        <img src="https://avatars.mds.yandex.net/i?id=daf84b076e73307b1b423400d8c8ad90-5235603-images-thumbs&n=13" alt="Тема 2">
                        <h3>Решения задач по программированию</h3>
                    </article>

                    <article class="project-card">
                        <img src="https://avatars.mds.yandex.net/i?id=7db8ba086e5525c4bd4bb5068a8386ea_l-6961938-images-thumbs&n=13" alt="Тема 3">
                        <h3>Первыми узнавать обновления ПО</h3>
                    </article>
                </div>
            </section>

            <section class="latest-articles">
                <h2>Какие функции есть у нашего бота</h2>
                <div class="articles-list">
                    <article class="article-item">
                        <h3>Справочник</h3>
                        <p>Он хранит материал о всех темах языка программирования Python.<br> <b>Справочник</b> — это книга, издание или электронный ресурс,
                        содержащий информацию по определённой теме, обычно организованную в виде таблиц, списков, определений, или других форм,
                        предназначенных для быстрого поиска и использования.</p>
                    </article>
                    <article class="article-item">
                        <h3>Задачи</h3>
                        <p>Они позволяют пользователю практиковаться на изученном материале из раздела "Справочник".<br><b>Задачи в программировании</b> — это небольшие упражнения, в которых нужно
                        написать программу для решения поставленной задачи.</p>
                    </article>
                    <article class="article-item">
                        <h3>Узнать больше</h3>
                        <p>Вкладка "Узнать больше" (или аналогичная) нужна для того, чтобы предоставить пользователю дополнительную информацию о каком-либо предмете,
                        товаре, услуге или концепции. Она служит для углубления понимания и расширения контекста, который был представлен в начальной информации.</p>
                    </article>
                </div>
            </section>
            <section class="latest-articles">
                <h2>Qr код чат-бота "Developer bot"</h2>
                <div style="text-align: center">
                    <a href="http://qrcoder.ru" target="_blank"><img src="https://qr-online.ru/qrfiles/d071ae816407dc043b4ce1234d532168.png" width="300" height="360" border="0" title="QR код"></a>
                </div>
            </section>

            <footer class="site-footer">
                <p>&copy; 2025 Pandas Site.</p>
            </footer>

        </body>
        </html>
    '''
    return render_template_string(html_content)




@app.route('/resh_EGE')
def resh_EGE():
    html_content = '''
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <title>Подготовка к ЕГЭ</title>
        </head>

            <style>

            body {
                font-family: 'Poppins', sans-serif;
                margin: 0;
                padding: 0;
                background-color: #f0f4f8;
                color: #444;
                line-height: 1.6;
                {
                    margin: 0;
                    font-family: sans-serif;
                  }

            .container {
                    position: relative;
                    width: 100%;
                    height: 100vh;
                    overflow: hidden;
                  }

            .menu-trigger {
                    position: absolute;
                    top: 0;
                    right: 0;
                    width: 40px;
                    height: 40px;
                    background-color: #333;
                    cursor: pointer;
                    display: flex;
                    justify-content: center;
                    align-items: center;
                    z-index: 10; 
                  }

            .menu-trigger::before,
            .menu-trigger::after {
                    content: '';
                    position: absolute;
                    width: 20px;
                    height: 2px;
                    background-color: white;
                    transition: transform 0.3s ease;
            }

            .menu-trigger::before {
                    transform: translateY(-6px);
            }

                  .menu-trigger::after {
                    transform: translateY(6px);  
                  }

                  .menu-trigger.active::before {
                    transform: translateY(0) rotate(45deg);
                  }

                  .menu-trigger.active::after {
                    transform: translateY(0) rotate(-45deg); 
                  }


                  .menu {
                    position: fixed; 
                    top: 0;
                    right: -300px;
                    width: 300px;
                    height: 100%;
                    background-color: #f0f0f0;
                    padding: 20px;
                    box-shadow: -5px 0 10px rgba(0, 0, 0, 0.2); /* Тень */
                    transition: right 0.3s ease-in-out;
                    z-index: 5; 
                  }

                  .menu.active {
                    right: 0;
                  }

                  .menu ul {
                    list-style: none;
                    padding: 0;
                    margin: 0;
                  }

                  .menu li {
                    padding: 10px 0;
                    border-bottom: 1px solid #ccc;
                  }

                  .menu a {
                    text-decoration: none;
                    color: #333;
                    display: block;
                  }

                  .menu a:hover {
                    color: #007bff;
                  }

                  .content {
                    padding: 20px;
                  }

            }

            a {
                color: #6c5ce7; 
                text-decoration: none;
                transition: color 0.3s ease;
            }

            a:hover {
                color: #4834d4;
            }

            .btn-primary {
                display: inline-block;
                padding: 12px 25px;
                background-color: #6c5ce7;
                color: white;
                border-radius: 30px;
                text-decoration: none;
                font-weight: 500;
                transition: background-color 0.3s ease;
            }

            .btn-primary:hover {
                background-color: #4834d4;
            }

            .site-header {
                background-color: #fff;
                padding: 20px;
                box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
                position: relative;
                overflow: hidden; 
            }

            .site-nav {
                display: flex;
                justify-content: space-between;
                align-items: center;
            }

            .nav-logo a {
                font-size: 26px;
                font-weight: 600;
                color: #222;
            }

            .nav-links {
                list-style: none;
                padding: 0;
                margin: 0;
                display: flex;
            }

            .nav-links li {
                margin-left: 30px;
            }

            .nav-links li a {
                color: #555;
                font-weight: 500;
            }

            .burger-menu {
                display: none;
                flex-direction: column;
                cursor: pointer;
            }

            .burger-menu span {
                height: 2px;
                width: 25px;
                background-color: #333;
                margin-bottom: 5px;
                border-radius: 2px;
            }

            .hero-section {
                text-align: center;
                padding: 80px 20px;
            }

            .hero-section h1 {
                font-size: 2.5em;
                margin-bottom: 20px;
                font-weight: 700;
                color: #222;
            }

            .hero-section p {
                font-size: 1.2em;
                color: #666;
                margin-bottom: 40px;
            }

            .site-header::before {
                content: "";
                position: absolute;
                top: -100px;
                left: -100px;
                width: 300px;
                height: 300px;
                background-color: rgba(108, 92, 231, 0.1); 
                border-radius: 50%;
                z-index: 0; 
            }

            .featured-projects {
                padding: 60px 20px;
                background-color: #fff;
                box-shadow: 0 2px 10px rgba(0, 0, 0, 0.05);
                margin-bottom: 40px;
            }

            .featured-projects h2 {
                text-align: center;
                margin-bottom: 40px;
                font-size: 2.5em;
                font-weight: 600;
                color: #222;
            }

            .projects-grid {
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(320px, 1fr));
                gap: 30px;
                padding: 0 20px;
            }

            .project-card {
                background-color: #f9f9f9;
                border-radius: 10px;
                overflow: hidden;
                box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
                transition: transform 0.3s ease;
            }

            .project-card:hover {
                transform: translateY(-5px);
            }

            .project-card img {
                width: 100%;
                height: 220px;
                object-fit: cover;
            }

            .project-card h3 {
                padding: 20px;
                margin: 0;
                font-size: 1.3em;
                font-weight: 500;
                color: #333;
            }

            .project-card p {
                padding: 0 20px 20px;
                font-size: 1em;
                color: #555;
            }

            .latest-articles {
                padding: 30px 25px;
            }

            .latest-articles h2 {
                text-align: center;
                margin-bottom: 30px;
                font-size: 2.5em;
                font-weight: 600;
                color: #222;
            }

            .articles-list {
                display: flex;
                flex-direction: column;
                gap: 20px;
                padding: 0 20px;
            }

            .article-item {
                background-color: #fff;
                padding: 30px;
                border-radius: 10px;
                box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
                transition: transform 0.3s ease;
            }

            .article-item:hover {
                transform: translateY(-3px);
            }

            .article-item h3 {
                margin: 0 0 10px;
                font-size: 1.2em;
                font-weight: 500;
                color: #333;
            }

            .article-item p {
                color: #555;
                font-size: 1em;
            }

            .site-footer {
                background-color: #333;
                color: #eee;
                text-align: center;
                padding: 30px;
            }


            @media (max-width: 768px) {
                .nav-links {
                    display: none;
                }

                .burger-menu {
                    display: flex;
                }

                .projects-grid {
                    grid-template-columns: 1fr; 
                }
            }

            body {
                margin: 0;
                font-family: sans-serif;
            }

            .container {
                position: relative;
                min-height: 100vh; 
                display: flex;       
            }

            .content {
                flex: 1;           
                padding: 20px;
            }

            .menu-wrapper {
                position: relative;
                height: 100%;    
            }

            .menu-trigger {
                width: 40px;        
                height: 100%;     
                background-color: #333;
                color: white;  
                cursor: pointer;   
                display: flex;     
                flex-direction: column; 
                justify-content: center;
                align-items: center;  
                z-index: 2;      
            }

            .menu-trigger span {
                display: block;  
                width: 20px;    
                height: 2px;   
                background-color: white;
                margin: 3px 0;      
            }


            .menu {
                position: absolute;  
                top: 0;              
                right: -250px;  
                width: 250px; 
                height: 100%;     
                background-color: #f0f0f0;
                padding: 20px;       
                box-shadow: -2px 0 5px rgba(0, 0, 0, 0.2); 
                transition: right 0.3s ease-in-out; 
                z-index: 1;         
            }


            .menu ul {
                list-style: none; 
                padding: 0;        
                margin: 0;          
            }

            .menu li {
                padding: 10px 0;    
                border-bottom: 1px solid #ccc;
            }

            .menu a {
                text-decoration: none;
                color: #333;    
                display: block;     
            }

            .menu a:hover {
                color: #007bff;    
            }


            .menu-wrapper:hover .menu {
                right: 0;        
            }



            .fancy-button {
                display: inline-block;
                padding: 12px 24px;
                font-size: 16px;
                text-decoration: none;
                color: #fff;
                background-color: #4CAF50; 
                border: none;
                border-radius: 4px;
                cursor: pointer;
                transition: background-color 0.3s ease; 
                box-shadow: 0 2px 5px rgba(0, 0, 0, 0.2); 
            }

            .fancy-button:hover {
                background-color: #3e8e41; 
            }

            .fancy-button.rounded {
                border-radius: 25px;
            }
            
            nav {
                padding: 0.7rem 0;
                position: sticky;
                top: 0;
                z-index: 1000;
            }
            
            nav a {
                color: #000000;
                text-decoration: none;
                margin: 0 1rem;
                font-size: 1.1rem;
                transition: color 0.3s ease;
            }
            
            nav a:hover {
                color: #DAA520;
            }
            
            .container {
                max-width: 670px;
                margin: 2rem auto;
                padding: 0 1rem;
            }
            
            .attraction {
                background: #fff;
                border-radius: 8px;
                margin-bottom: 0rem;
                overflow: hidden;
                box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                transition: transform 0.3s ease, box-shadow 0.3s ease;
            }
            

            
            .attraction img {
                width: 100%;
                height: auto;
                display: block;
            }
            
            
            .attraction h2 {
                margin: 1rem 0 0.5rem;
                font-size: 1.8rem;
                color: #333;
                text-align: center;
            }
            
            .attraction p {
                margin: 0 1.5rem 1.5rem;
                font-size: 1.2rem;
                text-align: justify;
            }
            nav a {
                display: block;
                margin-top: 0.1px;
                font-size: 18px;
            }
            h1 {
                text-align: center;
            }
            
            #outer
            {
                width:100%;
                text-align: center;
            }
            
            
            .button {
                display: inline-block;
                padding: 8px 35px;
                background: #7395AE; 
                color: #fff;
                text-decoration: none;
                border-radius: 8px;
                transition: all 0.3s ease;
                font-weight: 500;
                box-shadow: 0 4px 8px rgba(0, 0, 0, 0.15); 
            }
        
            .button:hover {
                transform: translateY(-2px);
                box-shadow: 0 6px 12px rgba(0, 0, 0, 0.2);
            }
        
            .button-small {
                padding: 8px 16px;
                font-size: 0.9rem;
            }
            
            </style>


            <!DOCTYPE html>
            <html lang="ru">
            <head>
                <meta charset="UTF-8">
                <meta name="viewport" content="width=device-width, initial-scale=1.0">
                <title>Подготовка к ЕГЭ</title>

            </head>
            <body>

                <div class="menu-wrapper">
                    <div class="menu-trigger">
                        <span></span>
                        <span></span>
                        <span></span>
                    </div>

                    <nav class="menu">
                        <h2>Меню</h2>
                        <ul>
                            <li><a href="/">Главная</a></li>
                            <li><a href="/tg_bot">Наш тг бот</a></li>
                            <li><a href="/resh_EGE">Подготовка к ЕГЭ</a></li>
                            <li><a href="/isc_int">Искуственный интелект (ИИ)</a></li>
                            <li><a href="/test">Тест. Python testing</a></li>
                        </ul>
                    </nav>
                </div>


                <header class="site-header">
                    <nav class="site-nav">
                        <div class="nav-logo">
                            <a href="#">Pandas</a>
                        </div> 
                    </nav>

                    <div class="hero-section">
                        <h1>Подготовка к ЕГЭ по информатике</h1>
                        <p>Готовимся вместе!</p>
                        <head>
                          <style type="text/css">
                            html {
                              scroll-behavior: smooth;
                            }
                          </style>
                        </head>
                        <body id="body">
                          <a href="#foo" class="fancy-button rounded">Приступить к изучению</a>
                         <div id="foo"></div>
                        </body>
                    </div>
                </header>

                <h1>Тренировачные варианты</h1>
                <div id="outer">
                    <div class="hero-text">
                        <a href="/var_1" class="button" style="width: 95px; height: 27px; margin-right: 0.3%;">Вариант 1</a>
                        <a href="/var_2" class="button" style="width: 95px; height: 27px; margin-right: 0.3%;">Вариант 2</a>
                        <a href="/var_3" class="button" style="width: 95px; height: 27px; margin-right: 0.3%;">Вариант 3</a>
                        <a href="/var_4" class="button" style="width: 95px; height: 27px; margin-right: 0.3%;">Вариант 4</a><br>
                        <a href="/var_5" class="button" style="width: 95px; margin-top: 0.62%; height: 27px; margin-right: 0.3%;">Вариант 5</a>
                        <a href="/var_6" class="button" style="width: 95px; height: 27px; margin-right: 0.3%;">Вариант 6</a>
                        <a href="/var_7" class="button" style="width: 95px; height: 27px; margin-right: 0.3%;">Вариант 7</a>
                        <a href="/var_8" class="button" style="width: 95px; height: 27px; margin-right: 0.3%;">Вариант 8</a><br>
                        <a href="/var_9" class="button" style="width: 95px; margin-top: 0.62%; height: 27px; margin-right: 0.3%;">Вариант 9</a>
                        <a href="/var_10" class="button" style="width: 95px; height: 27px; margin-right: 0.3%;">Вариант 10</a>
                        <a href="/var_11" class="button" style="width: 95px; height: 27px; margin-right: 0.3%;">Вариант 11</a>
                        <a href="/var_12" class="button" style="width: 95px; height: 27px; margin-right: 0.3%;">Вариант 12</a>
                    </div>
                </div>


                <h1>Сборник заданий по типам и по темам</h1>
                <div class="container">
                    <div class="attraction" id="opred_infor">
                        <nav>
                            <a href="/zad_1">1.&nbsp&nbspАнализ информационных моделей</a>
                            <a href="/zad_2" style="margin-top: 0.3%;">2.&nbsp&nbspПостроение таблиц истинности логических выражений</a>
                            <a href="/zad_3" style="margin-top: 0.3%;">3.&nbsp&nbspПоиск информации в реляционных базах данных</a>
                            <a href="/zad_4" style="margin-top: 0.3%;">4.&nbsp&nbspКодирование и декодирование информации</a>
                            <a href="/zad_5" style="margin-top: 0.3%;">5.&nbsp&nbspАнализ и построение алгоритмов для исполнителей</a>
                            <a href="/zad_6" style="margin-top: 0.3%;">6.&nbsp&nbspОпределение результатов работы простейших алгоритмов</a>
                            <a href="/zad_7" style="margin-top: 0.3%;">7.&nbsp&nbspКодирование и декодирование информации. Передача информации</a>
                            <a href="/zad_8" style="margin-top: 0.3%;">8.&nbsp&nbspПеребор слов и системы счисления</a>
                            <a href="/zad_9" style="margin-top: 0.3%;">9.&nbsp&nbspРабота с таблицами</a>
                            <a href="/zad_10" style="margin-top: 0.3%;">10.&nbsp&nbspПоиск символов в текстовом редакторе</a>
                            <a href="/zad_11" style="margin-top: 0.3%;">11.&nbsp&nbspВычисление количества информации</a>
                            <a href="/zad_12" style="margin-top: 0.3%;">12.&nbsp&nbspВыполнение алгоритмов для исполнителей</a>
                            <a href="/zad_13" style="margin-top: 0.3%;">13.&nbsp&nbspОрганизация компьютерных сетей. Адресация</a>
                            <a href="/zad_14" style="margin-top: 0.3%;">14.&nbsp&nbspКодирование чисел. Системы счисления</a>
                            <a href="/zad_15" style="margin-top: 0.3%; ">15.&nbsp&nbspПреобразование логических выражений</a>
                            <a href="/zad_16" style="margin-top: 0.3%;">16.&nbsp&nbspРекурсивные алгоритмы</a>
                            <a href="/zad_17" style="margin-top: 0.3%;">17.&nbsp&nbspОбработки числовой последовательности</a>
                            <a href="/zad_18" style="margin-top: 0.3%;">18.&nbsp&nbspРобот-сборщик монет</a>
                            <a href="/zad_19" style="margin-top: 0.3%;">19.&nbsp&nbspВыигрышная стратегия. Задание 1</a>
                            <a href="/zad_20" style="margin-top: 0.3%;">20.&nbsp&nbspВыигрышная стратегия. Задание 2</a>
                            <a href="/zad_21" style="margin-top: 0.3%;">21.&nbsp&nbspВыигрышная стратегия. Задание 3</a>
                            <a href="/zad_22" style="margin-top: 0.3%;">22.&nbsp&nbspМногопроцессорные системы</a>
                            <a href="/zad_23" style="margin-top: 0.3%;">23.&nbsp&nbspОператор присваивания и ветвления. Перебор вариантов, построение дерева</a>
                            <a href="/zad_24" style="margin-top: 0.3%;">24.&nbsp&nbspОбработка символьных строк</a>
                            <a href="/zad_25" style="margin-top: 0.3%;">25.&nbsp&nbspОбработка целочисленной информации</a>
                            <a href="/zad_26" style="margin-top: 0.3%;">26.&nbsp&nbspОбработка целочисленной информации</a>
                            <a href="/zad_27" style="margin-top: 0.3%;">27.&nbsp&nbspПрограммирование</a>
                        </nav>
                    </div>
                </div>


        <footer class="site-footer">
            <p>&copy; 2025 Pandas Site.</p>
        </footer>

        </body>
        </html>
        '''

    return render_template_string(html_content)


@app.route('/zad_1')
def zad_1():
    html_content = '''
        <!DOCTYPE html>
        <html lang="ru">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <meta name="description" content="ЕГЭ. Задание № 1">
            <title>ЕГЭ. Задание № 1</title>
            <link rel="stylesheet" href="2.css">

            <style>
            body {
                font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                margin: 0;
                padding: 0;
                color: #444;
                background: #f4f4f9;
                line-height: 1.6;
            }


            header {
                background: linear-gradient(135deg, #3b5998, #3b5998);
                color: #fff;
                text-align: center;
                padding: 2rem 0;
                box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
            }

            header h1 {
                margin: 0;
                font-size: 2.5rem;
                letter-spacing: 1px;
            }


            header p {
                font-size: 1.2rem;
                margin-top: 0.5rem;
            }

            nav {
                text-align: center;
                padding: 0.7rem 0;
                position: sticky;
                top: 0;
                z-index: 1000;
            }

            nav a {
                color: #000000;
                text-decoration: none;
                margin: 0 1rem;
                font-size: 1.1rem;
                transition: color 0.3s ease;
            }

            nav a:hover {
                color: #DAA520;
            }

            .container {
                max-width: 750px;
                margin: 2rem auto;
                padding: 0 1rem;

            }

            .attraction {
                background: #fff;
                border-radius: 8px;
                margin-bottom: 2rem;
                overflow: hidden;
                box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                transition: transform 0.3s ease, box-shadow 0.3s ease;
            }

            .attraction:hover {
                transform: scale(1.03);
                box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
            }



            .attraction h2 {
                margin: 1rem 0 0.5rem;
                font-size: 1.8rem;
                color: #333;
                text-align: center;
            }

            .attraction p {
                margin: 0 1.5rem 1.5rem;
                font-size: 0.9rem;
                text-align: justify;
            }
            #outer
            {
                width:100%;
                text-align: center;
            }

            .text-for-jobtype {
              display: none;
            }

            #jt-webapp:checked~#t-webapp {
              display: block;
            }


        </style>
        </head>
        <body>
            <header>
                <h1>Задание № 1</h1>
                <p>Анализ информационных моделей</p>
            </header>

            <div class="container">
                <div class="attraction" id="zad1">
                    <h2>Задача 1</h2>
                    <p>На рисунке справа схема дорог Н-ского района изображена в виде графа, в таблице содержатся сведения о дорогах между населенными пунктами
                        (звездочка означает, что дорога между соответствующими городами есть). Так как таблицу и схему рисовали независимо друг от друга, то нумерация
                        населённых пунктов в таблице никак не связана с буквенными обозначениями на графе. Определите номера населенных пунктов A и G в таблице.
                        В ответе запишите числа в порядке возрастания без разделителей.</p>

                    <img src="{{ url_for('static', filename='zad1.png') }}" alt="Схема дорог" style="max-width: 500px; display: block; margin: 10px 0; ">


                    <input type="radio" name="jobtype" id="jt-webapp" />
                    <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                    <p class="text-for-jobtype" id="t-webapp">Сопоставим населённые пункты графа и населённые пункты в таблице. Нам необходимо определить номера
                        населенных пунктов A и G. Из В ведут пять дорог. Таким образом, В — 4. Проверим первый пункт: из первого пункта есть дорога во второй, а из второго
                        есть путь в три пункта. Получается, что D — 2. Следовательно, номера 1, 2 и 6 не подходят. Остаются два населенных пункта — 3 и 5. Это и есть ответ.
                        Записываем ответ в порядке возрастания без разделителей.<br>  <b>Ответ: 35.</b></p>

                </div>
                <div class="attraction" id="zad2">
                    <h2>Задача 2</h2>
                    <p>На рисунке слева изображена схема дорог Н-ского района, в таблице звёздочкой обозначено наличие дороги из одного населённого пункта в другой.
                        Отсутствие звёздочки означает, что такой дороги нет. Каждому населённому пункту на схеме соответствует его номер в таблице, но неизвестно, какой именно
                        номер. Определите, какие номера населённых пунктов в таблице могут соответствовать населённым пунктам A и G на схеме. В ответе запишите эти два номера в
                        возрастающем порядке без пробелов и знаков препинания.</p>

                    <img src="{{ url_for('static', filename='zad2.png') }}" alt="Схема дорог" style="max-width: 570px; display: block; margin: 10px 0; ">

                    <input type="radio" name="jobtype" id="jt-webapp" />
                    <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                    <p class="text-for-jobtype" id="t-webapp">Сопоставим населённые пункты графа и населённые пункты в таблице. Необходимо определить номера населенных
                        пунктов A и G. Из F ведут шесть дорог. Таким образом, F — 3. Заметим, что из пунктов A и G нет дороги в населённые пункты C и E, из которых идут 2
                        дороги. Следовательно, пункты 6 и 7 — это либо A, либо G.<br> <b>Ответ: 67.</b></p>

                </div>
                <div class="attraction" id="zad3">
                    <h2>Задача 3</h2>
                    <p>На рисунке слева изображена схема дорог Н-ского района, в таблице звёздочкой обозначено наличие дороги из одного населённого пункта в другой.
                        Отсутствие звёздочки означает, что такой дороги нет. Каждому населённому пункту на схеме соответствует его номер в таблице, но неизвестно, какой именно
                        номер. Определите, какие номера населённых пунктов в таблице могут соответствовать населённым пунктам B и C на схеме. В ответе запишите эти два номера в
                        возрастающем порядке без пробелов и знаков препинания.</p>

                        <img src="{{ url_for('static', filename='zad3.png') }}" alt="Схема дорог" style="max-width: 570px; display: block; margin: 10px 0; ">

                    <input type="radio" name="jobtype" id="jt-webapp" />
                    <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                    <p class="text-for-jobtype" id="t-webapp">Заметим, что D — единственная вершина степени 2, которая связана с вершинами степени 3— B и C, связанными с
                        остальными вершинами степени 2. Значит, D соответствует П4. Таким образом, населённым пунктам B и C соответствуют пункты П2 и П6.<br> <b>Ответ: 26.</b></p>

                </div>
                <div class="attraction" id="zad4">
                    <h2>Задача 4</h2>
                    <p>На рисунке справа схема дорог Н-ского района изображена в виде графа, в таблице содержатся сведения о длинах этих дорог (в километрах).
                        Так как таблицу и схему рисовали независимо друг от друга, нумерация населённых пунктов в таблице никак не связана с буквенными обозначениями на
                        графе. Определите длину дороги из пункта Г в пункт Е. В ответе запишите целое число.</p>

                        <img src="{{ url_for('static', filename='zad4.png') }}" alt="Схема дорог" style="max-width: 570px; display: block; margin: 10px 0; ">

                    <input type="radio" name="jobtype" id="jt-webapp" />
                    <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                    <p class="text-for-jobtype" id="t-webapp">Сопоставим населённые пункты графа и населённые пункты в таблице. Из Г ведут четыре дороги. Только из
                        пункта П8 ведут четыре дороги, следовательно, пункт П8 — это и есть Г. Из Е ведут три дороги. Из пунктов П1, П3, П5, П6 также ведут три дороги.
                        Заметим, что из Е дороги идут в пункты с двумя, четырьмя и двумя дорогами. Сопоставляя с таблицей, получим, что Е соответствует пункту П1. Длина
                        дороги из П1 в П8 равна 18.<br> <b>Ответ: 18.</b></p>

                </div>
                <div class="attraction" id="zad5">
                    <h2>Задача 5</h2>
                    <p>На рисунке справа схема дорог Н-ского района изображена в виде графа; в таблице слева содержатся сведения о протяжённости каждой из этих дорог
                        (в километрах). Так как таблицу и схему рисовали независимо друг от друга, то нумерация населённых пунктов в таблице никак не связана с буквенными
                        обозначениями на графе. Определите, какова длина дороги из пункта Б в пункт В. В ответе запишите целое число— так, как оно указано в таблице.</p>

                        <img src="{{ url_for('static', filename='zad5.png') }}" alt="Схема дорог" style="max-width: 520px; display: block; margin: 10px 0; ">

                    <input type="radio" name="jobtype" id="jt-webapp" />
                    <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                    <p class="text-for-jobtype" id="t-webapp">Из Б ведут три дороги. Из пунктов П1, П2, П4 также ведут три дороги. Из Е ведёт одна дорога — в Д.
                        Заметим из таблицы, что из пункта П3 ведёт одна дорога в пункт П4, следовательно, П3 — это пункт Е, а П4 — пункт Д. Из В ведут четыре дороги.
                        Только из пункта П5 ведут четыре дороги, следовательно, пункт П5 — это и есть В. Из пункта А ведут две дороги: в пункт Б и пункт В. Из таблицы видно,
                        что только пункт П6 имеет ровно две дороги из него: в П1 и П5. Как замечено ранее, П5 соответствует пункту В, следовательно, Б — это пункт П1. Таким
                        образом, длина дороги из Б в В равна 8.<br><b>Ответ: 8.</b></p>

                </div>
                <div class="attraction" id="zad6">
                    <h2>Задача 6</h2>
                    <p>На рисунке справа схема дорог Н-ского района изображена в виде графа; в таблице слева содержатся сведения о протяжённости каждой из этих дорог
                        (в километрах). Так как таблицу и схему рисовали независимо друг от друга, то нумерация населённых пунктов в таблице никак не связана с буквенными
                        обозначениями на графе. Определите, какова протяжённость дороги из пункта Д в пункт Е. В ответе запишите целое число— так, как оно указано в таблице.</p>

                        <img src="{{ url_for('static', filename='zad6.png') }}" alt="Схема дорог" style="max-width: 610px; display: block; margin: 10px 0; ">

                    <input type="radio" name="jobtype" id="jt-webapp" />
                    <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                    <p class="text-for-jobtype" id="t-webapp">Из Ж ведут пять дорог. Только из пункта П1 ведут пять дорог. Из А ведёт одна дорога. Только из пункта П3 ведёт
                        одна дорога. Из Б ведёт четыре дороги. Только из пункта П5 ведёт четыре дороги. Из В ведут две дороги: одна — в Ж, другая — в Б. Из пункта П7 также ведут
                        две дороги: одна — в Ж, другая — в Б, следовательно, пункт П7 — это пункт В. Из пункта П4 ведут две дороги: одна — в Ж, другая — в пункт П2, на графе
                        осталась только дорога Г, соответствующая данным условиям. Таким образом, пункт П4 — это пункт Г, а пункт П2 — это пункт Д. Остались только пункты Е и П6,
                        значит, пункт Е и есть пункт П6. Таким образом, длина дороги из пункта Д в пункт Е равна 25.<br><b>Ответ: 25.</b></p>
                </div>

                <div id="outer">
                    <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                </div>


            </div>
        </body>
        </html>
    '''
    return render_template_string(html_content)


@app.route('/zad_4')
def zad_4():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 4">
               <title>ЕГЭ. Задание № 4</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 4</h1>
                   <p>Кодирование и декодирование информации</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>По каналу связи передаются сообщения, содержащие только семь букв: А, Б, Г, И, М, Р, Я. Для передачи используется двоичный код,
                           удовлетворяющий условию Фано. Кодовые слова для некоторых букв известны: А — 010, Б — 011, Г — 100. Какое <b>наименьшее</b> количество двоичных
                           знаков потребуется для кодирования слова МАГИЯ?</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">Следующая буква должна кодироваться как 11, поскольку 10 мы взять не можем. 100 взять не можем из-за Г,
                           значит, следующая буква должна быть закодирована кодом 101. Следующая буква должна кодироваться как 000, поскольку 00 взять не можем, иначе не
                           останется кодовых слов для оставшейся буквы, которые удовлетворяют условию Фано. Значит, последняя буква будет кодироваться как 001. Тогда наименьшее
                           количество двоичных знаков, которые потребуются для кодирования слова МАГИЯ, равно 2 + 3 + 3 + 3 + 3 = 14.<br> <b>Ответ: 14.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>По каналу связи передаются сообщения, содержащие только семь букв: А, Б, И, К, Л, О, С. Для передачи используется двоичный код, удовлетворяющий
                           условию Фано. Кодовые слова для некоторых букв известны: А — 001, И — 01, С — 10. Какое наименьшее количество двоичных знаков потребуется для
                           кодирования слова КОЛОБОК?</p>
                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">Букву О закодируем кодовым словом 000, поскольку буква О повторяется в слове КОЛОБОК 3 раза. Букву К
                       закодируем кодовым словом 110, поскольку буква К повторяется в слове КОЛОБОК 2 раза. Буквы Б и Л закодируем кодовыми словами 1110 и 1111 соответственно.
                       Тогда наименьшее количество двоичных знаков, которые потребуются для кодирования слова КОЛОБОК, равно 3 + 3 + 4+ 3 + 4 + 3 + 3 = 23.<br> <b>Ответ: 23.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>Для кодирования некоторой последовательности, состоящей из букв К, Л, М, Н, решили использовать неравномерный двоичный код, удовлетворяющий
                           условию Фано. Для буквы Н использовали кодовое слово 0, для буквы К — кодовое слово 10. Какова наименьшая возможная суммарная длина всех четырёх
                           кодовых слов?</p>
                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">Найдём наиболее короткие представления для всех букв. Кодовые слова 01 и 00 использовать нельзя, поскольку
                           тогда нарушается условие Фано. Используем, например, для буквы Л кодовое слово 11. Тогда для четвёртой буквы нельзя подобрать кодовое слово, не
                           нарушая условие Фано. Следовательно, для оставшихся двух букв нужно использовать трёхзначные кодовые слова. Закодируем буквы Л и М кодовыми словами
                           110 и 111. Тогда суммарная длина всех четырёх кодовых слов равна 1 + 2 + 3 + 3 = 9.<br> <b>Ответ: 9.</b></p>

                   </div>
                   <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>Для кодирования некоторой последовательности, состоящей из букв И, К, Л, М, Н, решили использовать неравномерный двоичный код, удовлетворяющий
                           условию Фано. Для буквы Н использовали кодовое слово 0, для буквы К — кодовое слово 10. Какова наименьшая возможная суммарная длина всех пяти кодовых
                           слов?</p>
                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">Нельзя использовать кодовые слова, которые начинаются с 0 или 10. 11 также не можем использовать, поскольку
                           тогда мы больше не сможем взять никакое другое кодовое слово, а нам их нужно пять. Поэтому берём трёхзначное 110. 111 опять же не можем использовать,
                           потому что понадобиться ещё одно кодовое слово, а вместе с этим не останется больше свободных. Теперь осталось взять всего два слова, и это будут 1110
                           и 1111. Итого имеем 0, 10, 110, 1110 и 1111 — 14 символов.<br> <b>Ответ: 14.</b></p>

                   </div>
                   <div class="attraction" id="zad5">
                       <h2>Задача 5</h2>
                       <p>Для кодирования некоторой последовательности, состоящей из букв И, К, Л, М, Н, решили использовать неравномерный двоичный код, удовлетворяющий
                           условию Фано. Для буквы Л использовали кодовое слово 1, для буквы М — кодовое слово 01. Какова наименьшая возможная суммарная длина всех пяти
                           кодовых слов?</p>
                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">Условие Фано — никакое кодовое слово не может быть началом другого кодового слова. Поскольку уже имеется
                           кодовое слово 1, то никакое другое не может начинаться с 1. Только с 0. Также не может начинаться с 01, поскольку у нас уже есть 01. То есть любое
                           новое кодовое слово будет начинаться с 00. Но это не может быть 00, так как иначе мы не сможем взять больше ни одного кодового слова, поскольку все
                           более длинные слова начинаются либо с 1, либо с 00, либо с 01. Мы можем взять либо 000, либо 001. Но не оба сразу, поскольку опять же в таком случае
                           мы больше не сможем взять ни одного нового кода. Тогда возьмём 001. И так как нам осталось всего два кода, то можем взять 0000 и 0001. Итого имеем:
                           1, 01, 001, 0000, 0001. Всего 14 символов.<br><b>Ответ: 14.</b></p>

                   </div>
                   <div class="attraction" id="zad6">
                       <h2>Задача 6</h2>
                       <p>По каналу связи передаются сообщения, содержащие только семь букв: А, Б, Г, И, Н, Р, Т. Для передачи используется двоичный код, удовлетворяющий
                           условию Фано. Кодовые слова для некоторых букв известны: Г — 110, И — 01, Т — 10. Какое наименьшее количество двоичных знаков потребуется для
                           кодирования слова БАРАБАН?</p>
                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">Букву А закодируем кодовым словом 000, поскольку буква А повторяется в слове БАРАБАН 3 раза. Букву Б
                           закодируем кодовым словом 001, поскольку буква Б повторяется в слове БАРАБАН 2 раза. Буквы Р и Н закодируем кодовыми словами 1110 и 1111 соответственно.
                           Тогда наименьшее количество двоичных знаков, которые потребуются для кодирования слова БАРАБАН, равно 3 + 3 + 4 + 3 + 3 + 3 + 4 = 23.<br><b>Ответ: 23.</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_5')
def zad_5():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 5">
               <title>ЕГЭ. Задание № 5</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 5</h1>
                   <p>Анализ и построение алгоритмов для исполнителей</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>На вход алгоритма подаётся натуральное число N. Алгоритм строит по нему новое число R следующим образом.<br>1. Строится двоичная запись числа N.<br>
                            2. К этой записи дописываются справа ещё два разряда по следующему правилу:<br>
                            а) складываются все цифры двоичной записи, и остаток от деления суммы на 2 дописывается в конец числа (справа). Например, запись 11100 преобразуется
                            в запись 111001;<br>б) над этой записью производятся те же действия — справа дописывается остаток от деления суммы цифр на 2.<br>
                            Полученная таким образом запись (в ней на два разряда больше, чем в записи исходного числа N) является двоичной записью искомого числа R.<br>
                            Укажите минимальное число R, которое превышает 43 и может являться результатом работы алгоритма. В ответе это число запишите в десятичной системе.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">Если в числе было нечётное количество единиц, то в конец допишется 10. Если количество единиц чётное, то допишется 00. Рассмотрим числа, большие 43. Имеем:<br>
                            4410 = 1011002 — не может являться результатом работы алгоритма;<br>
                            4510 = 1011012 — не может являться результатом работы алгоритма;<br>
                            4610 = 1011102 — может являться результатом работы алгоритма, количество единиц (кроме последних двух разрядов) нечетное, и в последних двух
                            разрядах 10.<br> <b>Ответ: 46.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>На вход алгоритма подаётся натуральное число N. Алгоритм строит по нему новое число R следующим образом.<br>
                            1. Строится двоичная запись числа N.<br>
                            2. К этой записи дописываются справа ещё два разряда по следующему правилу: складываются все цифры двоичной записи:<br>
                            а) если сумма нечетная, к числу дописывается 11,<br>
                            б) если сумма четная, дописывается 00.<br>
                            Полученная таким образом запись (в ней на два разряда больше, чем в записи исходного числа N) является двоичной записью искомого числа R.
                            Укажите такое наименьшее число R, которое превышает 114 и может являться результатом работы алгоритма. В ответе это число запишите в десятичной
                            системе счисления.</p>
                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">Переведем число 11410 в двоичную систему: 11410 = 111 00102. Отсюда узнаем число на входе — 111002.
                       Следуя алгоритму, нужно проверить четность единиц. Количество единиц нечетно, следовательно, нужно добавить две единицы. Получаем число 115, оно
                       и является ответом, так как оно больше 114 и наименьшее из возможных.<br> <b>Ответ: 115.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>Автомат получает на вход трёхзначное число. По этому числу строится новое число по следующим правилам.<br>
                            1. Складываются первая и вторая, а также вторая и третья цифры исходного числа.<br>
                            2. Полученные два числа записываются друг за другом в порядке убывания (без разделителей).<br>
                            Пример. Исходное число: 348. Суммы: 3 + 4 = 7; 4 + 8 = 12. Результат: 127.<br>Укажите наименьшее число, в результате обработки которого автомат выдаст число 1412.</p>
                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">Пусть 12 = 3 + 9, тогда 14 выгодно разбить на сумму чисел 9 и 5. Наименьшее исходное число,
                           удовлетворяющее условиям задачи: 395.<br> <b>Ответ: 395.</b></p>

                   </div>
                   <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>Автомат получает на вход трёхзначное число. По этому числу строится новое число по следующим правилам.<br>
                            1. Перемножаются первая и вторая, а также вторая и третья цифры.<br>
                            2. Полученные два числа записываются друг за другом в порядке неубывания без разделителей.<br>
                            Пример. Исходное число: 631. Произведение: 6 · 3 = 18; 3 · 1 = 3. Результат: 318.</p>
                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">Поскольку числа записаны в порядке неубывания, одно из произведений двух разрядов равно 6, другое — 21.
                           Для того чтобы число было наименьшим, необходимо, чтобы в старших разрядах находилась как можно меньшая цифра. Следовательно, сумма старших разрядов
                           должна быть меньшей. Представим 6 как произведение 2 и 3, это — первые две цифры искомого числа. Тогда третья цифра 21 : 3 = 7. Следовательно, искомое
                           число — 237.<br> <b>Ответ: 237.</b></p>  
                   </div>

                   <div class="attraction" id="zad5">
                       <h2>Задача 5</h2>
                       <p>Автомат получает на вход трёхзначное число. По этому числу строится новое число по следующим правилам.<br>
                            1. Складываются первая и вторая, а также вторая и третья цифры исходного числа.<br>
                            2. Полученные два числа записываются друг за другом в порядке убывания (без разделителей).<br>
                            Пример. Исходное число: 348. Суммы: 3 + 4 = 7; 4 + 8 = 12. Результат: 127.<br>
                            Укажите наименьшее число, в результате обработки которого автомат выдаст число 159.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">Поскольку числа записаны в порядке убывания, одна сумма цифр двух разрядов равна 15, другая — 9. Для того,
                           чтобы число было наименьшим, необходимо, чтобы в старших разрядах находилась как можно меньшая цифра, следовательно, сумма старших разрядов должна быть
                           меньшей. При разложении 9 на слагаемые необходимо, чтобы одно из них было минимально возможным, поэтому представим 9 как сумму 1 и 8, это — первые две
                           цифры искомого числа. Тогда третья цифра 15 − 8 = 7. Следовательно, искомое число — 187.<br> <b>Ответ: 187.</b></p>
                    </div>
                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_6')
def zad_6():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 6">
               <title>ЕГЭ. Задание № 6</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 6</h1>
                   <p>Определение результатов работы простейших алгоритмов</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>Исполнитель Черепаха действует на плоскости с декартовой системой координат. В начальный момент Черепаха находится в начале координат, её
                            голова направлена вдоль положительного направления оси ординат, хвост опущен. При опущенном хвосте Черепаха оставляет на поле след в виде линии.
                            В каждый конкретный момент известно положение исполнителя и направление его движения. У исполнителя существует две команды: Вперёд n
                            (где n — целое число), вызывающая передвижение Черепахи на n единиц в том направлении, куда указывает её голова, и Направо m
                            (где m — целое число), вызывающая изменение направления движения на m градусов по часовой стрелке.<br>
                            Запись <b>Повтори k [Команда1 Команда2 … КомандаS]</b> означает, что последовательность из S команд повторится k раз.
                            Черепахе был дан для исполнения следующий алгоритм: <b>Повтори 7 [Вперёд 10 Направо 120]</b>.
                            Определите, сколько точек с целочисленными координатами будут находиться внутри области, ограниченной линией, заданной данным алгоритмом.
                            Точки на линии учитывать не следует.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">count = 0<br>
                            for x in range(1, 10):<br>
                            &emsp;for y in range(1, 10):<br>
                            &emsp;&emsp;if -x / 3 ** 0.5 + 10 > y > x / 3 ** 0.5:<br>
                            &emsp;&emsp;&emsp;count += 1<br>
                            print(count)<br> <b>Ответ: 38.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>Исполнитель Черепаха действует на плоскости с декартовой системой координат. В начальный момент Черепаха находится в начале координат, её голова
                           направлена вдоль положительного направления оси ординат, хвост опущен. При опущенном хвосте Черепаха оставляет на поле след в виде линии. В каждый
                           конкретный момент известно положение исполнителя и его движения. У исполнителя существует две команды: Вперёд n (где n — целое число),
                           вызывающая передвижение Черепахи на n единиц в том направлении, куда указывает её голова, и Направо m (где m — целое число), вызывающая изменение
                           направления движения на m градусов по часовой стрелке. Запись <b>Повтори k [Команда1 Команда2 … КомандаS]</b> означает, что последовательность из S команд
                           повторится k раз. Черепахе был дан для исполнения следующий алгоритм: <b>Повтори 5 [Вперёд 9 Направо 120]</b>.<br>
                           Определите, сколько точек с целочисленными координатами будут находиться внутри области, ограниченной линией, заданной данным алгоритмом.
                           Точки на линии учитывать не следует.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            count = 0<br>
                            for x in range(1, 9):<br>
                            &emsp;for y in range(1, 9):<br>
                            &emsp;&emsp;if -x / 3 ** 0.5 + 9 > y > x / 3 ** 0.5:<br>
                            &emsp;&emsp;&emsp;count += 1<br>
                            print(count)<br> <b>Ответ: 30.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>Исполнитель Черепаха действует на плоскости с декартовой системой координат. В начальный момент Черепаха находится в начале координат, её
                           голова направлена вдоль положительного направления оси ординат, хвост опущен. При опущенном хвосте Черепаха оставляет на поле след в виде линии.
                           В каждый конкретный момент известно положение исполнителя и направление его движения. У исполнителя существует две команды: Вперёд n (где n — целое
                           число), вызывающая передвижение Черепахи на n единиц в том направлении, куда указывает её голова, и Направо m (где m — целое число), вызывающая
                           изменение направления движения на m градусов по часовой стрелке. Запись <b>Повтори k [Команда1 Команда2 … КомандаS]</b> означает, что последовательность
                           из S команд повторится k раз. Черепахе был дан для исполнения следующий алгоритм: <b>Повтори 4 [Вперёд 14 Направо 120]</b>.<br>
                           Определите, сколько точек с целочисленными координатами будут находиться внутри области, ограниченной линией, заданной данным алгоритмом.
                           Точки на линии учитывать не следует.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            count = 0<br>
                            for x in range(1, 14):<br>
                            &emsp;for y in range(1, 14):<br>
                            &emsp;&emsp;if -x / 3 ** 0.5 + 14 > y > x / 3 ** 0.5:<br>
                            &emsp;&emsp;&emsp;count += 1<br>
                            print(count)<br> <b>Ответ: 78.</b></p>

                   </div>
                   <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>Исполнитель Черепаха действует на плоскости с декартовой системой координат. В начальный момент Черепаха находится в начале координат, её
                           голова направлена вдоль положительного направления оси ординат, хвост опущен. При опущенном хвосте Черепаха оставляет на поле след в виде линии.
                           В каждый конкретный момент известно положение исполнителя и направление его движения. У исполнителя существует две команды: Вперёд n (где n — целое
                           число), вызывающая передвижение Черепахи на n единиц в том направлении, куда указывает её голова, и Направо m (где m — целое число), вызывающая
                           изменение направления движения на m градусов по часовой стрелке. Запись <b>Повтори k [Команда1 Команда2 … КомандаS]</b> означает, что последовательность
                           из S команд повторится k раз. Черепахе был дан для исполнения следующий алгоритм: <b>Повтори 8 [Вперёд 6 Направо 120].</b><br>
                           Определите, сколько точек с целочисленными координатами будут находиться внутри области, ограниченной линией, заданной данным алгоритмом.
                           Точки на линии учитывать не следует.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            count = 0<br>
                            for x in range(1, 6):<br>
                            &emsp;for y in range(1, 6):<br>
                            &emsp;&emsp;if -x / 3 ** 0.5 + 6 > y > x / 3 ** 0.5:<br>
                            &emsp;&emsp;&emsp;count += 1<br>
                            print(count)<br> <b>Ответ: 13.</b></p>
                   </div>
                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_7')
def zad_7():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 7">
               <title>ЕГЭ. Задание № 7</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 7</h1>
                   <p>Кодирование и декодирование информации. Передача информации</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>Какой минимальный объём памяти (в Кбайт) нужно зарезервировать, чтобы можно было сохранить любое растровое изображение размером 128 × 128
                           пикселей при условии, что в изображении могут использоваться 256 различных цветов? В ответе запишите только целое число, единицу измерения писать
                           не нужно.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">Один пиксель кодируется 8 битами памяти, так как 2^8 = 256.<br>
                            Всего 128 · 128 = 2^7 · 2^7 = 2^14 пикселей.<br>
                            Тогда объем памяти, занимаемый изображением 2^14 · 8 = 2^17 бит = 2^14 байт = 2^4 Кбайт = 16 Кбайт.<br> <b>Ответ: 16.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>Какой минимальный объём памяти (в Кбайт) нужно зарезервировать, чтобы можно было сохранить любое растровое изображение размером 128 × 128 пикселей
                            при условии, что в изображении могут использоваться 128 различных цветов? В ответе запишите только целое число, единицу измерения писать не нужно.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">Один пиксель кодируется 7 битами памяти, поскольку используется 128 = 2^7 цветов.<br>
                            Всего 128 · 128 = 2^7 · 2^7 = 214 пикселей.<br>
                            Объем памяти, занимаемый изображением 2^14 · 7 = 7 · 2^11 байт = 7 · 2 Кбайт = 14 Кбайт.<br> <b>Ответ: 14.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>Сколько секунд потребуется обычному модему, передающему сообщения со скоростью 28800 бит/с, чтобы передать цветное растровое изображение
                           размером 640 х 480 пикселей, при условии, что цвет каждого пикселя кодируется тремя байтами?</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">Время t вычисляется по формуле t = Q / q, где Q — объем файла, q — cкорость передачи данных. Найдем объем файла:<br>
                           Q = 640 * 480 * 3 байт = 921600 байт = 7372800 бит.<br>
                           Тогда время t равно<br>
                           t = 7372800 бит / 28800 бит/с = 256 с.<br>
                           <b>Ответ: 256.</b></p>

                   </div>
                   <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>Какой минимальный объём памяти (в Кбайт) нужно зарезервировать, чтобы можно было сохранить любое растровое изображение размером 320 × 640 пикселей
                            при условии, что в изображении могут использоваться 256 различных цветов? В ответе запишите только целое число, единицу измерения писать не нужно.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">Заметим, что 256 = 2^8, то есть для хранения цвета одного пиксела изображения нужно использовать
                       8 бит = 1 байт. Значит, для хранения изображения размером 320 × 640 пикселей нужно использовать:<br>
                       1 · 320 · 640 = 10 · 25 · 10 · 26 = 100 · 211 байт = 200 Кбайт.
                       <br> <b>Ответ: 200.</b></p>
                   </div>

                   <div class="attraction" id="zad4">
                       <h2>Задача 5</h2>
                       <p>Производится звукозапись музыкального фрагмента в формате стерео (двухканальная запись) с частотой дискретизации 32 кГц и 32- битным разрешением.
                           Результаты записываются в файл, сжатие данных не производится; размер полученного файла 40 Мбайт. Затем производится повторная запись этого же
                           фрагмента в формате моно (одноканальная запись) с частотой дискретизации 16 кГц и 16- битным разрешением. Сжатие данных не производилось.<br>
                           Укажите размер файла в Мбайт, полученного при повторной записи. В ответе запишите только целое число, единицу измерения писать не нужно.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">Получаем систему:<br>
                            40 (Мбайт) = 2 (количество каналов) · 32000 (частота) · 4 (разрешение в байтах) · X (время в секундах).<br>
                            V (Мбайт) = 1 (количество каналов) · 16000 (частота) · 2 (разрешение в байтах) · X (время в секундах).<br>
                            Тогда v = 40 : (2 · 2 · 2) = 5 Мбайт.
                       <br> <b>Ответ: 5.</b></p>
                   </div>

                   <div class="attraction" id="zad4">
                       <h2>Задача 6</h2>
                       <p>Музыкальный фрагмент был записан в формате квадро (четырёхканальная запись), оцифрован и сохранён в виде файла без использования сжатия данных.
                           Размер полученного файла без учёта размера заголовка файла — 12 Мбайт. Затем тот же музыкальный фрагмент был записан повторно в формате моно и
                           оцифрован с разрешением в 2 раза выше и частотой дискретизации в 1,5 раза меньше, чем в первый раз. Сжатие данных не производилось. Укажите размер
                           в Мбайт файла, полученного при повторной записи. В ответе запишите только целое число, единицу измерения писать не нужно. Искомый объём не
                           учитывает размера заголовка файла.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">Найдём размер файла, получившегося при повторной записи:<br>
                           (12 * 2) : (1.5 * 4) = 4
                           <br> <b>Ответ: 4.</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_8')
def zad_8():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 8">
               <title>ЕГЭ. Задание № 8</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 8</h1>
                   <p>Перебор слов и системы счисления</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>Сколько слов длины 5, начинающихся с гласной буквы, можно составить из букв Е, Г, Э? Каждая буква может входить в слово несколько раз.
                            Слова не обязательно должны быть осмысленными словами русского языка.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                           На первом месте может стоять две буквы: Е или Э, на остальных — три. Таким образом, можно составить 2 · 3 · 3 · 3 · 3 = 162 слова.
                           <br> <b>Ответ: 162.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>Сколько слов длины 5, начинающихся с согласной буквы и заканчивающихся гласной буквой, можно составить из букв З, И, М, А? Каждая буква может
                            входить в слово несколько раз. Слова не обязательно должны быть осмысленными словами русского языка.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                       В конце может стоять две буквы: И или А, а в начале — буквы З или М. Таким образом, можно составить 2 · 4^3 · 2 = 256 слов.
                       <br> <b>Ответ: 256.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>Вася составляет 5 - буквенные слова, в которых есть только буквы С, Л, О, Н, причём буква С используется в каждом слове ровно 1 раз.
                           Каждая из других допустимых букв может встречаться в слове любое количество раз или не встречаться совсем. Словом считается любая допустимая
                           последовательность букв, не обязательно осмысленная. Сколько существует таких слов, которые может написать Вася?</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Пусть С стоит в слове на первом месте. Тогда на каждое из оставшихся 4 мест можно поставить независимо одну из 3 букв.<br>
                            То есть всего 3 * 3 * 3 * 3 = 81 вариант.<br>
                            Таким образом, С можно по очереди поставить на все 5 мест, в каждом случае получая 81 вариант.<br>
                            Итого получается 81 * 5 = 405 слов.<br>
                           <b>Ответ: 405.</b></p>

                   </div>
                   <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>Все 5 - буквенные слова, составленные из букв А, О, У, записаны в алфавитном порядке.<br>Вот начало списка:<br>
                            1.ААААА<br>
                            2.ААААО<br>
                            3.ААААУ<br>
                            4.АААОА<br>
                            ……<br>
                            Запишите слово, которое стоит на 210 - м месте от начала списка.
                            </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        a = {0: "А", 1: "О", 2: "У"}<br>
                        k = 0<br>
                        for i in range(0, len(a)):<br>
                        &emsp;for j in range(0, len(a)):<br>
                        &emsp;&emsp;for g in range(0, len(a)):<br>
                        &emsp;&emsp;&emsp;for m in range(0, len(a)):<br>
                        &emsp;&emsp;&emsp;&emsp;for n in range(0, len(a)):<br>
                        &emsp;&emsp;&emsp;&emsp;&emsp;k += 1<br>
                        &emsp;&emsp;&emsp;&emsp;&emsp;if k == 210:<br>
                        &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;print(a[i], a[j], a[g], a[m], a[n], end=" ")
                       <br> <b>Ответ: УОУАУ.</b></p>
                   </div>

                   <div class="attraction" id="zad4">
                       <h2>Задача 5</h2>
                       <p>Все 5 - буквенные слова, составленные из букв А, Н, П, записаны в алфавитном порядке.<br>
                        Вот начало списка:<br>
                        1.ААААА<br>
                        2.ААААН<br>
                        3.ААААП<br>
                        4.АААНА<br>
                        5.АААНН<br>
                        ...<br>
                        Запишите слово, которое стоит на 201 - м месте от начала списка.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        a = {0: "А", 1: "Н", 2: "П"}<br>
                        k = 0<br>
                        for i in range(0, len(a)):<br>
                        &emsp;for j in range(0, len(a)):<br>
                        &emsp;&emsp;for g in range(0, len(a)):<br>
                        &emsp;&emsp;&emsp;for m in range(0, len(a)):<br>
                        &emsp;&emsp;&emsp;&emsp;for n in range(0, len(a)):<br>
                        &emsp;&emsp;&emsp;&emsp;&emsp;k += 1<br>
                        &emsp;&emsp;&emsp;&emsp;&emsp;if k == 201:<br>
                        &emsp;&emsp;&emsp;&emsp;&emsp;&emsp;print(a[i], a[j], a[g], a[m], a[n], end=" ")
                       <br> <b>Ответ: ПННАП.</b></p>
                   </div>

                   <div class="attraction" id="zad4">
                       <h2>Задача 6</h2>
                       <p>Шифр кодового замка представляет собой последовательность из пяти символов, каждый из которых является цифрой от 1 до 4. Сколько различных
                           вариантов шифра можно задать, если известно, что цифра 1 встречается ровно два раза, а каждая из других допустимых цифр может встречаться в шифре
                           любое количество раз или не встречаться совсем?</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Количество способов поставить две 1 на пять позиций - 5 * 4/2 = 10<br>
                            После того, как определили позиции двух 1, на оставшиеся позиции можем поставить любое из трёх чисел, это можно сделать 3^3 = 27 способами.<br>
                            Итого всего 10 * 27 = 270 кодов.
                           <br> <b>Ответ: 270.</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_11')
def zad_11():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 11">
               <title>ЕГЭ. Задание № 11</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 11</h1>
                   <p>Вычисление количества информации</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>При регистрации в компьютерной системе каждому пользователю выдаётся пароль, состоящий из 15 символов и содержащий только символы из 12-символьного
                       набора: А, В, C, D, Е, F, G, H, К, L, M, N. В базе данных для хранения сведений о каждом пользователе отведено одинаковое и минимально возможное
                       целое число байт. При этом используют посимвольное кодирование паролей, все символы кодируют одинаковым и минимально возможным количеством бит.
                       Кроме собственно пароля, для каждого пользователя в системе хранятся дополнительные сведения, для чего отведено 12 байт на одного пользователя.<br>
                       Определите объём памяти (в байтах), необходимый для хранения сведений о 50 пользователях. В ответе запишите только целое число — количество байт.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                           На кодирование одного символа из 12-буквенного алфавита требуется 4 бита. Тогда на один пароль необходимо 4 * 15 = 60 бит. Минимальное
                           количество байт, вмещающее 60 бит, — 8. Итого на одного пользователя необходимо 8 + 12 = 20 байт. А на 50 пользователей нужно 20 * 50 = 1000 байт.
                           <br> <b>Ответ: 1000.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>При регистрации в компьютерной системе каждому пользователю выдаётся пароль, состоящий из 15 символов и содержащий только символы из 12-символьного
                           набора: А, В, C, D, Е, F, G, H, K, L, M, N. В базе данных для хранения сведений о каждом пользователе отведено одинаковое и минимально возможное целое
                           число байт. При этом используют посимвольное кодирование паролей, все символы кодируют одинаковым и минимально возможным количеством бит. Кроме
                           собственно пароля, для каждого пользователя в системе хранятся дополнительные сведения, для чего выделено целое число байт; это число одно и то
                           же для всех пользователей. Для хранения сведений о 20 пользователях потребовалось 400 байт. Сколько байт выделено для хранения дополнительных
                           сведений об одном пользователе? В ответе запишите только целое число — количество байт.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                           Согласно условию, в номере могут быть использованы 12 букв. Известно, что с помощью N бит можно закодировать 2^N различных вариантов.<br>
                           Поскольку 2^3 < 12 < 2^4, то для записи каждого из 12 символов необходимо 4 бита.<br>
                           Для хранения всех 15 символов пароля нужно 4 · 15 = 60 бит, а так как для записи используется целое число байт, то берём ближайшее не меньшее значение,<br>
                           кратное восьми, это число 64= 8 · 8 бит (8 байт).<br>
                           Пусть количество памяти, отведенное под дополнительные сведения, равно x, тогда:<br>
                           20 * (8 + x) = 400<br>
                           x = 12
                       <br> <b>Ответ: 12.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>При регистрации в компьютерной системе каждому пользователю выдаётся пароль, состоящий из 11 символов и содержащий только символы
                           А, Б, В, Г, Д, Е. Каждый такой пароль в компьютерной программе записывается минимально возможным и одинаковым целым количеством байт, при этом
                           используют посимвольное кодирование и все символы кодируются одинаковым и минимально возможным количеством бит. Определите, сколько байт необходимо
                           для хранения 20 паролей.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Согласно условию, в пароле могут быть использованы 6 символов. Известно, что с помощью N бит можно закодировать 2^N различных вариантов.<br>
                            Поскольку 2^2 < 6 < 2^3, то для записи каждого из 6 символов необходимо 3 бита.<br>
                            Для хранения всех 11 символов пароля нужно 3 · 11 = 33 бита, а так как для записи используется целое число байт, то берём ближайшее<br>
                            не меньшее значение, кратное восьми, это число 40 = 5 · 8 бит = 5 байт.<br>
                            Тогда для записи двадцати паролей необходимо 5 · 20 = 100 байт.<br>
                           <b>Ответ: 100.</b></p>

                   </div>
                   <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>При регистрации в компьютерной системе каждому пользователю выдаётся пароль, состоящий из 21 символов и содержащий только символы
                       A, D, F, H, X, Y, Z (таким образом, используется 7 различных символов). Каждый такой пароль в компьютерной программе записывается минимально
                       возможным и одинаковым целым количеством байт (при этом используют посимвольное кодирование и все символы кодируются одинаковым и минимально
                       возможным количеством бит). Определите объём памяти в байтах, отводимый этой программой для записи 40 паролей.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Согласно условию, в номере могут быть использованы 7 букв. Известно, что с помощью N бит можно закодировать 2^N различных вариантов.<br>
                            Поскольку 2^2 < 7 < 2^3, то для записи каждого из 7 символов необходимо 3 бита.<br>
                            Для хранения всех 21 символов номера нужно 3 · 21 = 63 бита, а так как для записи используется целое число байт, то берём ближайшее не меньшее
                            значение, кратное восьми, это число 64 = 8 · 8 бит (8 байт).<br>
                            Тогда 40 паролей занимают 8 · 40 = 320 байт.
                            <br> <b>Ответ: 320.</b></p>
                   </div>

                   <div class="attraction" id="zad4">
                       <h2>Задача 5</h2>
                       <p>При регистрации в компьютерной системе каждому пользователю выдаётся пароль, состоящий из 6 символов и содержащий только символы из 7-буквенного
                           набора Н, О, Р, С, Т, У, X. В базе данных для хранения сведений о каждом пользователе отведено одинаковое и минимально возможное целое число байт.
                           При этом используют посимвольное кодирование паролей, все символы кодируются одинаковым и минимально возможным количеством бит. Кроме собственно
                           пароля для каждого пользователя в системе хранятся дополнительные сведения, для чего отведено 10 байт.<br>Определите объём памяти, необходимый
                           для хранения сведений о 100 пользователях. (Ответ дайте в байтах.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                           Согласно условию, в пароле могут быть использованы 7 символов. Известно, что с помощью N бит можно закодировать 2^N различных вариантов.<br>
                           Поскольку 22 < 7 < 23, то для записи каждого из 7 символов необходимо 3 бита.<br>
                           Для хранения всех 6 символов номера нужно 3 · 6 = 18 бит, а так как для записи используется целое число байт, то берём ближайшее не
                           меньшее значение, кратное восьми: это число 24 = 8 · 3 бит (3 байт).<br>
                           Тогда 100 паролей занимают 3 · 100 = 300 байт. Сведения занимают 100 · 10 = 1000 байт. Итого 1300 байт.
                           <br> <b>Ответ: 1300.</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_12')
def zad_12():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 12">
               <title>ЕГЭ. Задание № 12</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 12</h1>
                   <p>Выполнение алгоритмов для исполнителей</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>Исполнитель Редактор получает на вход строку цифр и преобразовывает её. Редактор может выполнять две команды, в обеих командах v и w
                       обозначают цепочки цифр.<br>
                        А) заменить (v, w).<br>
                        Эта команда заменяет в строке первое слева вхождение цепочки v на цепочку w. Например, выполнение команды заменить (111, 27) преобразует строку 05111150 в строку
                        0527150. Если в строке нет вхождений цепочки v, то выполнение команды заменить (v, w) не меняет эту строку.<br>
                        Б) нашлось (v).<br>
                        Эта команда проверяет, встречается ли цепочка v в строке исполнителя Редактор. Если она встречается, то команда возвращает логическое значение «истина»,
                        в противном случае возвращает значение «ложь». Строка исполнителя при этом не изменяется.<br>
                        <br>
                        Какая строка получится в результате применения приведённой ниже программы к строке, состоящей из 68 идущих подряд цифр 8? В ответе запишите
                        полученную строку.<br>
                        <br>
                        НАЧАЛО<br>
                        ПОКА нашлось (222) ИЛИ нашлось (888)<br>
                        &emsp;ЕСЛИ нашлось (222)<br>
                        &emsp;&emsp;ТО заменить (222, 8)<br>
                        &emsp;&emsp;ИНАЧЕ заменить (888, 2)<br>
                        &emsp;КОНЕЦ ЕСЛИ<br>
                        КОНЕЦ ПОКА<br>
                        КОНЕЦ

                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">

                        s='8'*68<br>
                        while ('222' in s) or ('888' in s):<br>
                        &emsp;if ('222' in s): <br>
                        &emsp;&emsp;s=s.replace ('222','8',1)<br>
                        &emsp;else:<br>
                        &emsp;&emsp;s=s.replace ('888','2',1)<br>
                        print(s)

                           <br> <b>Ответ: 28.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>Исполнитель Редактор получает на вход строку цифр и преобразует её.<br>
                            Редактор может выполнять две команды, в обеих командах v и w обозначают цепочки цифр.<br>
                            А) заменить (v, w).<br>
                            Эта команда заменяет в строке первое слева вхождение цепочки v на цепочку w. Например, выполнение команды заменить
                            (111, 27) преобразует строку 05111150 в строку 0527150.
                            Если в строке нет вхождений цепочки v, то выполнение команды заменить (v, w) не меняет эту строку.<br>
                            Б) нашлось (v).<br>
                            Эта команда проверяет, встречается ли цепочка v в строке исполнителя Редактор. Если она встречается, то команда возвращает логическое
                            значение «истина», в противном случае возвращает значение «ложь». Строка исполнителя при этом не изменяется.<br><br>
                            Какая строка получится в результате применения приведённой ниже программы к строке, состоящей из 127 идущих подряд цифр 9?
                            В ответе запишите полученную строку.<br>
                            <br>
                            НАЧАЛО<br>
                            ПОКА нашлось (333) ИЛИ нашлось (999)<br>
                            &emsp;ЕСЛИ нашлось (333)<br>
                            &emsp;&emsp;ТО заменить (333, 9)<br>
                            &emsp;&emsp;ИНАЧЕ заменить (999, 3)<br>
                            &emsp;КОНЕЦ ЕСЛИ<br>
                            КОНЕЦ ПОКА<br>
                            КОНЕЦ
                            </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            s='9'*127<br>
                            while ('333' in s) or ('999' in s):<br>
                            &emsp;if ('333' in s):<br>
                            &emsp;&emsp;s=s.replace('333', '9', 1)<br>
                            &emsp;else:<br>
                            &emsp;&emsp;s=s.replace('999','3', 1)<br>
                            print(s)
                       <br> <b>Ответ: 339.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>
                       Исполнитель Редактор получает на вход строку цифр и преобразовывает её. Редактор может выполнять две команды, в обеих командах v и w обозначают
                       цепочки цифр.<br>
                        А) заменить (v, w).
                        Эта команда заменяет в строке первое слева вхождение цепочки v на цепочку w. Например, выполнение команды заменить (111, 27) преобразует строку 05111150 в строку 0527150.
                        Если в строке нет вхождений цепочки v, то выполнение команды заменить (v, w) не меняет эту строку.<br>
                        Б) нашлось (v).<br>
                        Эта команда проверяет, встречается ли цепочка v в строке исполнителя Редактор. Если она встречается, то команда возвращает логическое значение «истина»,
                        в противном случае возвращает значение «ложь». Строка исполнителя при этом не изменяется.<br><br>
                        Какая строка получится в результате применения приведённой ниже программы к строке, состоящей из цифры 1,
                        за которой следуют 80 идущих подряд цифр 8? В ответе запишите полученную строку.<br>
                        <br>
                        НАЧАЛО<br>
                        ПОКА нашлось (18) ИЛИ нашлось (288) ИЛИ нашлось (3888)<br>
                        &emsp;ЕСЛИ нашлось (18)<br>
                        &emsp;&emsp;ТО заменить (18, 2)<br>
                        &emsp;ИНАЧЕ ЕСЛИ нашлось (288)<br>
                        &emsp;&emsp;ТО заменить (288, 3)<br>
                        &emsp;ИНАЧЕ заменить (3888, 1)<br>
                        &emsp;&emsp;КОНЕЦ ЕСЛИ<br>
                        &emsp;КОНЕЦ ЕСЛИ<br>
                        КОНЕЦ ПОКА<br>
                        КОНЕЦ
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">

                        s = '1' + '8' * 80<br>
                        while '18' in s or '288' in s or '3888' in s:<br>
                        &emsp;if '18' in s:<br>
                        &emsp;&emsp;s = s.replace('18','2',1)<br>
                        &emsp;elif '288' in s:<br>
                        &emsp;&emsp;s = s.replace('288','3',1)<br>
                        &emsp;else:<br>
                        &emsp;&emsp;s = s.replace('3888', '1',1)<br>
                        print(s)<br>
                           <b>Ответ: 28.</b></p>

                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_13')
def zad_13():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 13">
               <title>ЕГЭ. Задание № 13</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 13</h1>
                   <p>Организация компьютерных сетей. Адресация</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>В терминологии сетей TCP/IP маска сети — это двоичное число, меньшее 2^32; в маске сначала (в старших разрядах) стоят единицы, а затем с некоторого
                       места нули. Маска определяет, какая часть IP-адреса узла сети относится к адресу сети, а какая — к адресу самого узла в этой сети. Обычно маска
                       записывается по тем же правилам, что и IP-адрес, — в виде четырёх байт, причём каждый байт записывается в виде десятичного числа. Адрес сети получается
                       в результате применения поразрядной конъюнкции к заданному IP-адресу узла и маске. Например, если IP-адрес узла равен 231.32.255.131, а маска равна
                       255.255.240.0, то адрес сети равен 231.32.240.0.<br>
                       Для узла с IP-адресом 224.128.112.142 адрес сети равен 224.128.64.0. Чему равен третий слева байт маски? Ответ запишите в виде десятичного числа.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Рассмотрим третий слева байт в IP-адресе узла и адресе сети, представим их в двоичном виде:<br>
                            11210 = 0111 00002; 6410 = 0100 00002.<br>
                            Маской сети является такое двоичное число, которое при поразрядной конъюнкции с IP-адресом узла даст адрес сети,
                            при этом первая часть числа состоит из единиц, а всё остальное — нули. Таким числом является 1100 00002 = 19210.
                            <br> <b>Ответ: 192.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>В терминологии сетей TCP/IP маска сети — это двоичное число, меньшее 232; в маске сначала (в старших разрядах) стоят единицы, а затем с
                            некоторого места нули. Маска определяет, какая часть IP-адреса узла сети относится к адресу сети, а какая — к адресу самого узла в этой сети.
                            Обычно маска записывается по тем же правилам, что и IP-адрес, — в виде четырёх байт, причём каждый байт записывается в виде десятичного числа.
                            Адрес сети получается в результате применения поразрядной конъюнкции к заданному IP-адресу узла и маске. Например, если IP-адрес узла равен
                            231.32.255.131, а маска равна 255.255.240.0, то адрес сети равен 231.32.240.0.<br>
                            Для узла с IP-адресом 224.128.114.142 адрес сети равен 224.128.64.0. Чему равен третий слева байт маски?
                            Ответ запишите в виде десятичного числа.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Рассмотрим третий слева байт в IP-адресе узла и адресе сети, представим их в двоичном виде:<br>
                            11410 = 0111 00102; 6410 = 0100 00002.<br>
                            Сравнивая два этих числа, получаем, что маска сети: 110000002 = 19210.
                       <br> <b>Ответ: 192.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>В терминологии сетей TCP/IP маской сети называется двоичное число,определяющее, какая часть IP-адреса узла сети относится к адресу сети, а
                            какая — к адресу самого узла в этой сети. Обычно маска записывается по тем же правилам, что и IP-адрес, — в виде четырёх байтов, причём каждый байт
                            записывается в виде десятичного числа. При этом в маске сначала (в старших разрядах) стоят единицы, а затем с некоторого разряда — нули. Адрес
                            сети получается в результате применения поразрядной конъюнкции к заданному IP-адресу узла и маске.<br>
                            Например, если IP-адрес узла равен 231.32.255.131, а маска равна 255.255.240.0, то адрес сети равен 231.32.240.0.<br>
                            Для узла с IP-адресом 111.81.208.27 адрес сети равен 111.81.192.0. Чему равно наибольшее возможное значение третьего слева байта маски?
                            Ответ запишите в виде десятичного числа.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Запишем третий байт IP-адреса и адреса сети в двоичной системе счисления:<br>
                            20810 = 110100002,<br>
                            19210 = 110000002.<br>
                            Видим, что два первых слева бита маски — единицы, а третий бит может быть как нулем, так и единицей. Для того чтобы
                            значение было наибольшим, этот бит должен быть равен единице. Получаем, что третий слева байт маски равен 111000002 = 22410.<br>
                            <b>Ответ: 224.</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>Маской подсети называется 32-разрядное двоичное число, которое определяет, какая часть IP-адреса компьютера относится к адресу сети,
                            а какая часть IP-адреса определяет адрес компьютера в подсети. В маске подсети старшие биты, отведенные в IP-адресе компьютера
                            для адреса сети, имеют значение 1; младшие биты, отведенные в IP-адресе компьютера для адреса компьютера в подсети, имеют значение 0.<br>
                            Если маска подсети 255.255.255.192 и IP-адрес компьютера в сети 10.18.134.220, то номер компьютера в сети равен _____.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            1. Поскольку первые три октета (октет — число маски, содержит 8 бит) все равны 255, то в двоичном виде они записываются как 24 единицы,
                            а значит, первые три октета определяют адрес сети.<br>
                            2. Запишем число 192 в двоичном виде: 19210 = 110000002<br>
                            3. Запишем последний октет IP-адреса компьютера в сети: 22010 = 110111002<br>
                            4. Сопоставим последний октет маски и адреса компьютера в сети:<br>
                            11000000,<br>
                            11011100.<br>
                            Жирным выделена нужная нам часть. Переведем её в десятичную систему счисления: 0111002 = 2810<br>
                            <b>Ответ: 28.</b></p>
                   </div>
                   <div class="attraction" id="zad5">
                       <h2>Задача 5</h2>
                       <p>Идентификатор некоторого ресурса сети Интернет имеет следующий вид:<br>
                            http://www.ftp.ru/index.html<br>
                            Какая часть этого идентификатора указывает на протокол, используемый для передачи ресурса? Выпишите нужную часть.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Протокол — часть адреса, стоящая до двоеточия.<br>
                            1. www — world wide web.<br>
                            2. ftp — название сайта.<br>
                            3. http — протокол.<br>
                            4. html — расширение файла с интернет страницей.<br>
                            <b>Ответ: http.</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_14')
def zad_14():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 14">
               <title>ЕГЭ. Задание № 14</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 14</h1>
                   <p>Кодирование чисел. Системы счисления</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>Сколько единиц содержится в двоичной записи значения выражения: 4^2020 + 2^2017 – 15?</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        x = 4**2020 + 2**2017 - 15<br>
                        s = ''<br>
                        while x != 0:<br>
                        &emsp;s += str(x % 2) <br>
                        &emsp;x //= 2<br>
                        s = s[::-1]<br>
                        print(s.count("1"))
                            <br> <b>Ответ: 2015.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>Значение арифметического выражения 9^8 + 3^5 − 9 записали в системе счисления с основанием 3. Сколько цифр 2 содержится в этой записи?</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        x = 9**8 + 3**5 - 9<br>
                        s = ''<br>
                        while x != 0: <br>
                        &emsp;s += str(x % 3)<br>
                        &emsp;x //= 3<br>
                        s = s[::-1]<br>
                        print(s.count("2"))
                        <br> <b>Ответ: 3.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>Значение выражения 1254 + 258 − 30 записали в системе счисления с основанием 5.<br>
                            Сколько цифр 4 содержится в этой записи?</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            x = 125**4 + 25**8 - 30<br>
                            s = '' <br>
                            while x != 0:<br>
                            &emsp;s += str(x % 5)<br>
                            &emsp;x //= 5<br>
                            s = s[::-1]<br>
                            print(s.count("4"))<br>
                            <b>Ответ: 10.</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>Операнды арифметического выражения записаны в системе счисления с основанием 15:<br>
                            123x5^15 + 1x233^15.<br>
                            В записи чисел переменной x обозначена неизвестная цифра из алфавита 15-ричной системы счисления. Определите наименьшее значение x,
                            при котором значение данного арифметического выражения кратно 14. Для найденного значения x вычислите частное от деления значения
                            арифметического выражения на 14 и укажите его в ответе в десятичной системе счисления. Основание системы счисления в ответе указывать не нужно.
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            for num in range(15):<br>
                            a = list(reversed([1, 2, 3, num, 5]))<br>
                            b = list(reversed([1, num, 2, 3, 3]))<br>
                            for i in range(5):<br>
                                &emsp;a[i] = a[i] * 15 ** i<br>
                                &emsp;b[i] = b[i] * 15 ** i<br>
                            if (sum(a) + sum(b)) % 14 == 0:<br>
                                &emsp;print((sum(a) + sum(b)) // 14)<br>
                                &emsp;break<br>
                            <b>Ответ: 8767.</b></p>
                   </div>
                   <div class="attraction" id="zad5">
                       <h2>Задача 5</h2>
                       <p>Операнды арифметического выражения записаны в системе счисления с основаниями 15 и 13:<br>
                           4Cx4^15 + x62A^13.<br>
                           В записи чисел переменной x обозначена неизвестная цифра из алфавита десятичной системы счисления. Определите наименьшее значение x, при котором
                           значение данного арифметического выражения кратно 121. Для найденного значения x вычислите частное от деления значения арифметического выражения
                           на 121 и укажите его в ответе в десятичной системе счисления. Основание системы счисления в ответе указывать не нужно.
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            for x in '0123456789':<br>
                            t = int('4C' + x + '4', 15) + int('' + x + '62A', 13)<br>
                            if t % 121 == 0:<br>
                                &emsp;print(t // 121)<br>
                                &emsp;break<br>
                            <b>Ответ: 234.</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_15')
def zad_15():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 15">
               <title>ЕГЭ. Задание № 15</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 15</h1>
                   <p>Преобразование логических выражений</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>Для какого наибольшего целого числа А формула<br>
                            ((x ≤ 9) →(x ⋅ x ≤ A)) ⋀ ((y ⋅ y ≤ A) → (y ≤ 9))<br>
                            тождественно истинна, то есть принимает значение 1 при любых целых неотрицательных x и y?</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            for a in range(300, 1, -1): <br>
                            k = 0<br>
                            for x in range(0, 300):<br>
                                &emsp;for y in range(0, 300):<br>
                                    &emsp;&emsp;if ((x <= 9) <= (x * x <= a)) and ((y*y <= a) <= (y <= 9)):<br>
                                        &emsp;&emsp;&emsp;k += 1<br>
                            &emsp;if k == 90_000:<br>
                                &emsp;&emsp;print(a)<br>
                                &emsp;&emsp;break
                            <br> <b>Ответ: 99.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>Сколько существует целых значений числа A, при которых формула<br>
                            ((x < A) → (x2 < 100)) ∧ ((y2 ≤ 64) → (y ≤ A))<br>
                            тождественно истинна при любых целых неотрицательных x и y?</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        count = 0 <br>
                        for a in range(1, 300):<br>
                            &emsp;k = 0<br>
                            &emsp;for x in range(0, 300):<br>
                                &emsp;&emsp;for y in range(0, 300):<br>
                                    &emsp;&emsp;&emsp;if ((x < a) <= (x**2 < 100)) and ((y**2 <= 64) <= (y <= a)):<br>
                                        &emsp;&emsp;&emsp;&emsp;k += 1<br>
                            &emsp;if k == 90_000:<br>
                                &emsp;&emsp;count += 1<br>
                        print(count)
                        <br> <b>Ответ: 3.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>Для какого наименьшего целого неотрицательного числа A выражение<br>
                            (3x + 4y ≠ 70) ∨ (A > x) ∨ (A > y)<br>
                            тождественно истинно при любых целых неотрицательных x и y?</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            for a in range(0, 300):<br>
                            k = 0<br>
                            for x in range(0, 300):<br>
                            &emsp;for y in range(0, 300):<br>
                            &emsp;&emsp;if (3*x + 4*y != 70) or (a > x) or (a > y):<br>
                            &emsp;&emsp;&emsp;k += 1<br>
                            if k == 90_000:<br>
                            &emsp;print(a)<br>
                            &emsp;break<br>
                            <b>Ответ: 11.</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>Обозначим через ДЕЛ(n, m) утверждение «натуральное число n делится без остатка на натуральное число m».<br>
                            Для какого наибольшего натурального числа А формула<br>
                            ¬ДЕЛ(x, А) → (ДЕЛ(x, 6) → ¬ДЕЛ(x, 4))<br>
                            тождественно истинна (то есть принимает значение 1 при любом натуральном значении переменной x)?
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            for a in range(100, 0, -1):<br>
                            k = 0<br>
                            for x in range(1, 1000):<br>
                            &emsp;if (x % a != 0) <= ((x % 6 == 0) <= (x % 4 != 0)):<br>
                            &emsp;&emsp;k += 1<br>
                            if k == 999:<br>
                            &emsp;print(a)<br>
                            &emsp;break<br>
                            <b>Ответ: 12.</b></p>
                   </div>
                   <div class="attraction" id="zad5">
                       <h2>Задача 5</h2>
                       <p>Обозначим через ДЕЛ(n, m) утверждение «натуральное число n делится без остатка на натуральное число m».<br>
                            Для какого наименьшего натурального числа А формула<br>
                            ДЕЛ(A, 45) ∧ (ДЕЛ(750, x) → (¬ДЕЛ(A, x) → ¬ДЕЛ(120, x)))<br>
                            тождественно истинна (то есть принимает значение 1 при любом натуральном значении переменной x)?
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            for A in range(1, 101):<br>
                            k = 0<br>
                            for x in range(1, 1000):<br>
                            &emsp;if (A % 45 == 0) and ((750 % x == 0) <= ((A % x != 0) <= (120 % x != 0))):<br>
                            &emsp;&emsp;k += 1<br>
                            if k == 999:<br>
                            &emsp;print(A)<br>
                            &emsp;break<br>
                            <b>Ответ: 90.</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_16')
def zad_16():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 16">
               <title>ЕГЭ. Задание № 16</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 16</h1>
                   <p>Рекурсивные алгоритмы</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>Алгоритм вычисления значения функции F(n), где n — натуральное число, задан следующими соотношениями:<br>
                            F(1) = 1;<br>
                            F(2) = 3;<br>
                            F(n) = F(n–1) * n + F(n–2) * (n – 1) при n > 2.<br>
                            Чему равно значение функции F(5)? В ответе запишите только натуральное число.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Последовательно находим:<br>
                            F(3) = F(2) * 3 + F(1) * 2 = 11;<br>
                            F(4) = F(3) * 4 + F(2) * 3 = 53;<br>
                            F(5) = F(4) * 5 + F(3) * 4 = 309.
                            <br> <b>Ответ: 309.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>Алгоритм вычисления значения функции F(n), где n — натуральное число, задан следующими соотношениями:<br>
                            F(1) = 1;<br>
                            F(2) = 2;<br>
                            F(n) = 2 * F(n–1) + (n – 2) * F(n–2) при n > 2.<br>
                            Чему равно значение функции F(6)? В ответе запишите только натуральное число.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Последовательно находим:<br>

                            F(3) = 2 * F(2) + (3 – 2) * F(1) = 5;<br>
                            F(4) = 2 * F(3) + (4 – 2) * F(2) = 14;<br>
                            F(5) = 2 * F(4) + (5 – 2) * F(3) = 43;<br>
                            F(6) = 2 * F(5) + (6 – 2) * F(4) = 142.
                            <br> <b>Ответ: 142.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>Алгоритм вычисления значения функции F(n), где n — натуральное число, задан следующими соотношениями:<br>
                            F(1) = 1;<br>
                            F(2) = 2;<br>
                            F(n) = F(n–1) − F(n–2) + 2 * n при n > 2.<br>
                            Чему равно значение функции F(6)? В ответе запишите только натуральное число.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        def F(n):<br>
                        &emsp;if n == 1:<br>
                        &emsp;&emsp;return 1<br>
                        &emsp;if n == 2:<br>
                        &emsp;&emsp;return 2<br>
                        &emsp;if n > 2:<br>
                        &emsp;&emsp;return F(n-1) - F(n-2) + 2 * n<br>
                        print(F(6))<br>
                        <b>Ответ: 15.</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>Алгоритм вычисления значения функции F(n), где n — натуральное число, задан следующими соотношениями:<br>
                            F(1) = 1;<br>
                            F(n) = F(n–1) · n при n > 1.<br>
                            Чему равно значение функции F(5)? В ответе запишите только натуральное число.
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Последовательно находим:<br>
                            F(2) = F(1) · 2 = 2;<br>
                            F(3) = F(2) · 3 = 6;<br>
                            F(4) = F(3) · 4 = 24;<br>
                            F(5) = F(4) · 5 = 120. <br>
                            <b>Ответ: 120.</b></p>
                   </div>
                   <div class="attraction" id="zad5">
                       <h2>Задача 5</h2>
                       <p>Алгоритм вычисления значения функции F(n), где n — натуральное число, задан следующими соотношениями:<br>
                            F(1) = 1;<br>
                            F(n) = F(n – 1) · (n + 1) при n > 1.<br>
                            Чему равно значение функции F(4)? В ответе запишите только натуральное число.
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Последовательно находим:<br>
                            F(2) = F(1) · 3 = 3;<br>
                            F(3) = F(2) · 4 = 12;<br>
                            F(4) = F(3) · 5 = 60.<br>
                            <b>Ответ: 60.</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_19')
def zad_19():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 19">
               <title>ЕГЭ. Задание № 19</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 19</h1>
                   <p>Выигрышная стратегия. Задание 1</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>
                            Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди, первый ход делает Петя.
                            За один ход игрок может добавить в кучу один или четыре камня либо увеличить количество камней в куче в пять раз. Например, имея кучу из
                            15 камней, за один ход можно получить кучу из 16, 19 или 75 камней. У каждого игрока, чтобы делать ходы, есть неограниченное количество камней.
                            Игра завершается в тот момент, когда количество камней в куче становится не менее 68.<br>
                            Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу, в которой будет 68 или больше камней. В начальный момент
                            в куче было S камней; 1 ≤ S ≤ 67.<br>
                            Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника. Описать стратегию игрока — значит,
                            описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника. В описание выигрышной
                            стратегии не следует включать ходы играющего по этой стратегии игрока, не являющиеся для него безусловно выигрышными, то есть не являющиеся
                            выигрышными независимо от игры противника.<br>
                            Известно, что Ваня выиграл своим первым ходом после неудачного первого хода Пети. Укажите минимальное значение S, когда такая ситуация возможна.
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Минимальное значение: S = 3. Петя может получить позицию 15, в которой Ваня может выиграть ходом 75. При меньших значениях S ни при каком
                            ходе Пети Ваня не сможет выиграть первым ходом.
                            <br> <b>Ответ: 3.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди, первый ход делает Петя.
                            За один ход игрок может добавить в кучу один или четыре камня либо увеличить количество камней в куче в пять раз. Например, имея кучу из
                            15 камней, за один ход можно получить кучу из 16, 19 или 75 камней. У каждого игрока, чтобы делать ходы, есть неограниченное количество камней.
                            Игра завершается в тот момент, когда количество камней в куче становится не менее 63.<br>
                            Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу, в которой будет 63 или больше камней. В начальный момент
                            в куче было S камней; 1 ≤ S ≤ 62.<br>                           
                            Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника. Описать стратегию игрока — значит,
                            описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника. В описание выигрышной
                            стратегии не следует включать ходы играющего по этой стратегии игрока, не являющиеся для него безусловно выигрышными, то есть не являющиеся
                            выигрышными независимо от игры противника.<br>
                            Известно, что Ваня выиграл своим первым ходом после неудачного первого хода Пети. Укажите минимальное значение S, когда такая ситуация возможна.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Минимальное значение: S = 3. Петя может получить позицию 15, в которой Ваня может выиграть ходом 75. При меньших значениях S ни при
                            каком ходе Пети Ваня не сможет выиграть первым ходом.
                            <br> <b>Ответ: 3.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежат две кучи камней. Игроки ходят по очереди, первый ход делает Петя.
                           За один ход игрок может добавить в одну из куч (по своему выбору) один камень или увеличить количество камней в куче в два раза. Например, пусть
                           в одной куче 10 камней, а в другой 5 камней; такую позицию в игре будем обозначать (10, 5). Тогда за один ход можно получить любую из
                           четырёх позиций: (11, 5), (20, 5), (10, 6), (10, 10). Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                           Игра завершается в тот момент, когда суммарное количество камней в кучах становится не менее 77. Победителем считается игрок, сделавший последний
                           ход, то есть первым получивший такую позицию, при которой в кучах будет 77 или больше камней.<br>
                           В начальный момент в первой куче было семь камней, во второй куче — S камней; 1 ≤ S ≤ 69.<br>
                           Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника. Описать стратегию игрока — значит,
                           описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника. В описание выигрышной
                           стратегии не следует включать ходы играющего по этой стратегии игрока, не являющиеся для него безусловно выигрышными, то есть не являющиеся
                           выигрышными независимо от игры противника.<br>
                            Известно, что Ваня выиграл своим первым ходом после неудачного первого хода Пети. Укажите минимальное значение S, когда такая ситуация возможна.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                       Заметим, что игра должна закончиться в 2 хода. Минимальное значение количества камней в обеих кучах, при котором игра заканчивается, — 77.
                       Эта ситуация возможна, например, когда в первой куче 7 камней, а во второй — 70. Значит, чтобы Ваня мог выиграть своим первым ходом, количество
                       камней во второй куче должно быть ≥35. Поскольку удваиванием число 35 получить нельзя, после первого хода Пети во второй куче должно получиться
                       36 камней. Это возможно при значении S = 18. При таком минимальном значении S Ваня выиграет своим первым ходом после неудачного хода Пети.<br>
                        <b>Ответ: 18.</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежат две кучи камней. Игроки ходят по очереди, первый ход делает Петя.
                           За один ход игрок может добавить в одну из куч один камень или увеличить количество камней в куче в четыре раза. Например, пусть в одной куче
                           6 камней, а в другой — 9 камней; такую позицию мы будем обозначать (6, 9). За один ход из позиции (6, 9) можно получить любую из
                           четырёх позиций: (7, 9), (24, 9), (6, 10), (6, 36). Чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                           Игра завершается в тот момент, когда суммарное количество камней в кучах становится не менее 61. Победителем считается игрок, сделавший
                           последний ход, то есть первым получивший позицию, в которой в кучах будет 61 или больше камней.<br>
                           В начальный момент в первой куче было 3 камня, во второй куче — S камней, 1 ≤ S ≤ 57.<br>             
                           Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника. Описать стратегию игрока — значит,
                           описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника. В описание выигрышной
                           стратегии не следует включать ходы играющего по ней игрока, которые не являются для него безусловно выигрышными, то есть не гарантируют
                           выигрыш независимо от игры противника.<br>
                           Известно, что Ваня выиграл своим первым ходом после неудачного первого хода Пети. Укажите минимальное значение S, когда такая ситуация возможна.
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Заметим, что игра должна закончиться в 2 хода. Минимальное значение количества камней в обеих кучах, при котором игра заканчивается, — 61.
                            Эта ситуация возможна, например, когда в первой куче 3 камня, а во второй — 58. Значит, чтобы Ваня мог выиграть своим первым ходом, количество
                            камней во второй куче после первого хода Пети должно быть ≥15. Это возможно при значении S = 4. При таком минимальном значении S Ваня выиграет
                            своим первым ходом после неудачного хода Пети.<br>
                            <b>Ответ: 4.</b></p>
                   </div>


                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_20')
def zad_20():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 19">
               <title>ЕГЭ. Задание № 19</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 20</h1>
                   <p>Выигрышная стратегия. Задание 2</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>
                            Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди, первый ход делает Петя.
                            За один ход игрок может добавить в кучу один или четыре камня либо увеличить количество камней в куче в пять раз. Например, имея кучу
                            из 15 камней, за один ход можно получить кучу из 16, 19 или 75 камней. У каждого игрока, чтобы делать ходы, есть неограниченное количество
                            камней. Игра завершается в тот момент, когда количество камней в куче становится не менее 68.<br>
                            Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу, в которой будет 68 или больше камней. В начальный момент
                            в куче было S камней; 1 ≤ S ≤ 67.<br>
                            Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника. Описать стратегию игрока — значит,
                            описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника. В описание выигрышной
                            стратегии не следует включать ходы играющего по этой стратегии игрока, не являющиеся для него безусловно выигрышными, то есть не являющиеся
                            выигрышными независимо от игры противника.<br>
                            Найдите два таких значения S, при которых у Пети есть выигрышная стратегия, причём одновременно выполняются два условия:<br>
                            — Петя не может выиграть за один ход;<br>
                            — Петя может выиграть своим вторым ходом независимо от того, как будет ходить Ваня.<br>
                            Найденные значения запишите в ответе в порядке возрастания без разделительных знаков.
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Возможные значения S: 9, 12. В этих случаях Петя, очевидно, не может выиграть первым ходом. Однако он может получить
                            кучу из 13 камней (при S = 9 нужно добавить 4 камня, при S = 12 нужно добавить 1 камень). Тогда после первого хода Вани
                            в куче будет 14 камней, или 17 камней, или 65 камней. Во всех случаях Петя увеличивает количество камней в куче в 5 раз
                            и выигрывает вторым ходом.
                            <br> <b>Ответ: 912.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди, первый ход делает Петя. За
                           один ход игрок может добавить в кучу один или четыре камня либо увеличить количество камней в куче в пять раз. Например, имея кучу из 15
                           камней, за один ход можно получить кучу из 16, 19 или 75 камней. У каждого игрока, чтобы делать ходы, есть неограниченное количество камней.
                            Игра завершается в тот момент, когда количество камней в куче становится не менее 63.<br>
                            Победителем считается игрок, сделавший последний ход, то емть первым получивший кучу, в которой будет 63 или больше камней. В начальный момент
                            в куче было S камней; 1 ≤ S ≤ 62.<br>
                            Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника. Описать стратегию игрока — значит,
                            описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника. В описание выигрышной
                            стратегии не следует включать ходы играющего по этой стратегии игрока, не являющиеся для него безусловно выигрышными, то есть не
                            являющиеся выигрышными независимо от игры противника.<br>
                            Найдите два таких значения S, при которых у Пети есть выигрышная стратегия, причём одновременно выполняются два условия:<br>
                            — Петя не может выиграть за один ход;<br>
                            — Петя может выиграть своим вторым ходом независимо от того, как будет ходить Ваня.<br>
                            Найденные значения запишите в ответе в порядке возрастания без разделительных знаков.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Возможные значения S: 8, 11. В этих случаях Петя, очевидно, не может выиграть первым ходом. Однако он может получить кучу из 12 камней
                            (при S = 8 нужно добавить 4 камня, при S = 11 нужно добавить 1 камень). Тогда после первого хода Вани в куче будет 13 камней, или
                            16 камней, или 60 камней. Во всех случаях Петя увеличивает количество камней в куче в 5 раз и выигрывает вторым ходом.
                            <br> <b>Ответ: 811.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>Два игрока, Паша и Вася, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди, первый ход делает Паша.
                       За один ход игрок может добавить в кучу один или четыре камня или увеличить количество камней в куче в пять раз. Игра завершается в тот
                       момент, когда количество камней в куче становится не менее 69. Победителем считается игрок, сделавший последний ход, то есть первым получивший
                       кучу, в которой будет 69 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 68.<br>
                        Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника. Описать стратегию игрока — значит,
                        описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника. В описание выигрышной
                        стратегии не следует включать ходы играющего по этой стратегии игрока, не являющиеся для него безусловно выигрышными, то есть не являющиеся
                        выигрышными независимо от игры противника.<br>
                        Найдите два таких значения S, при которых у Паши есть выигрышная стратегия, причём одновременно выполняются два условия:<br>
                        — Паша не может выиграть за один ход;<br>
                        — Паша может выиграть своим вторым ходом независимо от того, как будет ходить Вася.<br>
                        Найденные значения запишите в ответе в порядке возрастания без разделительных знаков.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                       Возможные значения S: 9, 12. В этих случаях Паша не может выиграть первым ходом. Однако для S = 9 и 12 он может получить кучу 13
                       (при S = 9 он увеличивает количество камней в куче на четыре, при S = 12 добавляет к куче 1 камень). Тогда после первого хода Васи в куче
                       будет 14 камней, или 17 камней, или 65 камней. Во всех случаях Паша увеличивает количество камней в куче в 5 раз и выигрывает вторым ходом.<br>
                        <b>Ответ: 912.</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди, первый ход делает Петя. За один
                       ход игрок может добавить в кучу один или два камня или увеличить количество камней в куче в три раза. Например, имея кучу из 15 камней, за один
                       ход можно получить кучу из 16, 17 или 45 камней. У каждого игрока, чтобы делать ходы, есть неограниченное количество камней. Игра завершается в
                       тот момент, когда количество камней в куче становится не менее 74. Победителем считается игрок, сделавший последний ход, то есть первым получивший
                       кучу, в которой будет 74 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 73.<br>
                        Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника. Описать стратегию игрока — значит,
                        описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника.<br>
                        Найдите три таких значения S, при которых у Пети есть выигрышная стратегия, причём одновременно выполняются два условия:<br>
                        — Петя не может выиграть за один ход;<br>
                        — Петя может выиграть своим вторым ходом независимо от того, как будет ходить Ваня.<br>
                        Найденные значения запишите в ответе в порядке возрастания без разделительных знаков.
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Возможные значения S: 22, 23, 8. В этих случаях Петя, очевидно, не может выиграть первым ходом. Однако он может получить кучу из 24 камней
                            (при S = 22 нужно добавить 2 камня, при S = 23 нужно добавить 1 камень, при S = 8 нужно утроить количество камней). Тогда после первого хода
                            Вани в куче будет 25 камней, или 26 камней, или 72 камня. Во всех случаях Петя увеличивает количество камней в куче в 3 раза и выигрывает
                            вторым ходом.<br>
                            <b>Ответ: 82223.</b></p>
                   </div>


                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_21')
def zad_21():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 21">
               <title>ЕГЭ. Задание № 21</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 21</h1>
                   <p>Выигрышная стратегия. Задание 3</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>
                            Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди, первый ход делает Петя.
                            За один ход игрок может добавить в кучу один или четыре камня либо увеличить количество камней в куче в пять раз. Например, имея кучу из
                            15 камней, за один ход можно получить кучу из 16, 19 или 75 камней. У каждого игрока, чтобы делать ходы, есть неограниченное количество камней.
                            Игра завершается в тот момент, когда количество камней в куче становится не менее 68.<br>                           
                            Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу, в которой будет 68 или больше камней. В начальный момент
                            в куче было S камней; 1 ≤ S ≤ 67.<br>                           
                            Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника. Описать стратегию игрока — значит,
                            описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника. В описание выигрышной
                            стратегии не следует включать ходы играющего по этой стратегии игрока, не являющиеся для него безусловно выигрышными, то есть не
                            являющиеся выигрышными независимо от игры противника.<br>                          
                            Найдите минимальное значение S, при котором одновременно выполняются два условия:<br>                            
                            — у Вани есть выигрышная стратегия, позволяющая ему выиграть первым или вторым ходом при любой игре Пети;<br>                            
                            — у Вани нет стратегии, которая позволит ему гарантированно выиграть первым ходом.
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Минимальное значение S: 8. После первого хода Пети в куче будет 9, 12 или 40 камней. Если в куче станет 40 камней, Ваня увеличит количество
                            камней в 5 раз и выиграет первым ходом. Когда в куче 9 или 12 камней, можно получить кучу из 13 камней (при S = 9 нужно
                            добавить 4 камня, при S = 12 нужно добавить 1 камень). Тогда после второго хода Пети в куче будет 14 камней, или 17 камней,
                            или 65 камней. Во всех случаях Ваня увеличивает количество камней в куче в 5 раз и выигрывает вторым ходом.
                            <br> <b>Ответ: 8.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>
                            Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди, первый ход делает Петя.
                            За один ход игрок может добавить в кучу один или четыре камня либо увеличить количество камней в куче в пять раз. Например, имея кучу из
                            15 камней, за один ход можно получить кучу из 16, 19 или 75 камней. У каждого игрока, чтобы делать ходы, есть неограниченное количество камней.
                            Игра завершается в тот момент, когда количество камней в куче становится не менее 63.<br>                           
                            Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу, в которой будет 63 или больше камней. В начальный момент
                            в куче было S камней; 1 ≤ S ≤ 62.<br>                           
                            Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника. Описать стратегию игрока — значит,
                            описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника. В описание выигрышной
                            стратегии не следует включать ходы играющего по этой стратегии игрока, не являющиеся для него безусловно выигрышными, то есть не
                            являющиеся выигрышными независимо от игры противника.<br>                          
                            Найдите минимальное значение S, при котором одновременно выполняются два условия:<br>                            
                            — у Вани есть выигрышная стратегия, позволяющая ему выиграть первым или вторым ходом при любой игре Пети;<br>                            
                            — у Вани нет стратегии, которая позволит ему гарантированно выиграть первым ходом.
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Минимальное значение S: 7. После первого хода Пети в куче будет 8, 11 или 35 камней. Если в куче станет 35 камней, Ваня увеличит
                            количество камней в куче в 5 раз и выиграет первым ходом. При S = 8 и S = 11 он может получить
                            кучу из 12 камней (при S = 8 нужно добавить 4 камня, при S = 11 нужно добавить 1 камень). Тогда после
                            второго хода Пети в куче будет 13 камней, или 16 камней, или 60 камней. Во всех случаях Ваня увеличивает количество камней в куче в 5 раз
                            и выигрывает вторым ходом.
                            <br> <b>Ответ: 7.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежат две кучи камней. Игроки ходят по очереди, первый ход делает Петя.
                       За один ход игрок может добавить в одну из куч один камень или увеличить количество камней в куче в четыре раза. Например, пусть в одной куче
                       6 камней, а в другой — 9 камней; такую позицию мы будем обозначать (6, 9). За один ход из позиции (6, 9) можно получить любую
                       из четырёх позиций: (7, 9), (24, 9), (6, 10), (6, 36). Чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                        Игра завершается в тот момент, когда суммарное количество камней в кучах становится не менее 61. Победителем считается игрок, сделавший последний
                        ход, то есть первым получивший позицию, в которой в кучах будет 61 или больше камней.<br>           
                        В начальный момент в первой куче было 3 камня, во второй куче — S камней, 1 ≤ S ≤ 57.<br>             
                        Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника. Описать стратегию игрока — значит,
                        описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника. В описание выигрышной
                        стратегии не следует включать ходы играющего по ней игрока, которые не являются для него безусловно выигрышными, то есть не гарантируют
                        выигрыш независимо от игры противника.<br>                 
                        Найдите минимальное значение S, при котором одновременно выполняются два условия:<br>                      
                        — у Вани есть выигрышная стратегия, позволяющая ему выиграть первым или вторым ходом при любой игре Пети;<br>
                        — у Вани нет стратегии, которая позволит ему гарантированно выиграть первым ходом.</p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        Минимальное значение S: 13. После первого хода Пети возможны позиции (4, 13), (12, 13), (3, 14), (3, 52). В позициях
                        (12, 13) и (3, 52) Ваня может выиграть первым ходом, умножив количество камней в любой куче. Из позиций (4, 13) и (3, 14)
                        Ваня может получить позицию (4, 14), в этом случае возникнет одна из позиций (5, 14), (16, 14), (4, 15), (4, 56).
                        В любой из перечисленных позиций Ваня может выиграть, умножив количество камней во второй куче.<br>
                        <b>Ответ: 13.</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди, первый ход делает Петя.
                       За один ход игрок может добавить в кучу один или два камня или увеличить количество камней в куче в три раза. Например, имея кучу из 15
                       камней, за один ход можно получить кучу из 16, 17 или 45 камней. У каждого игрока, чтобы делать ходы, есть неограниченное количество камней.
                       Игра завершается в тот момент, когда количество камней в куче становится не менее 65. Победителем считается игрок, сделавший последний ход,
                       то есть первым получивший кучу, в которой будет 65 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 64.<br>
                        Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника. Описать стратегию игрока — значит, описать,
                        какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника.<br>
                        Найдите минимальное значение S, при котором одновременно выполняются два условия:<br>
                        — у Вани есть выигрышная стратегия, позволяющая ему выиграть первым или вторым ходом при любой игре Пети;<br>
                        — у Вани нет стратегии, которая позволит ему гарантированно выиграть первым ходом.
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Минимальное значение S: 18. После первого хода Пети в куче будет 19 камней, 20 камней или 54 камня. Если в куче станет 54 камня,
                            Ваня утроит количество камней и выиграет первым ходом. В ситуации, когда в куче 19 или 20 камней, Ваня добавляет в кучу 2 или 1 камень
                            таким образом, чтобы получился 21 камень. В этом случае при любой игре Пети Ваня выигрывает своим следующим ходом.<br>
                            <b>Ответ: 18.</b></p>
                   </div>


                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_22')
def zad_22():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 22">
               <title>ЕГЭ. Задание № 22</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }


               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 22</h1>
                   <p>Многопроцессорные системы</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>
                            В файле содержится информация о совокупности N вычислительных процессов, которые могут выполняться параллельно или последовательно.
                            Будем говорить, что процесс B зависит от процесса A, если для выполнения процесса B необходимы результаты выполнения процесса A. В этом
                            случае процессы могут выполняться только последовательно.
                            Информация о процессах представлена в файле в виде таблицы. В первом столбце таблицы указан идентификатор процесса (ID), во втором столбце таблицы — время его выполнения
                            в миллисекундах, в третьем столбце перечислены с разделителем «;» ID процессов, от которых зависит данный процесс. Если процесс является независимым, то в
                            таблице указано значение 0.<br>
                            Типовой пример организации данных в файле:
                            <img src="{{ url_for('static', filename='zad1_22.png') }}" alt="Схема дорог" style="max-width: 500px; display: block; margin: 10px 0; ">
                            Определите минимальное время, через которое завершится выполнение всей совокупности процессов, при условии, что все независимые друг от
                            друга процессы могут выполняться параллельно. Выполните задания, используя данные из файла ниже:<br>
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=115989" style="text-align:center; display:block;" download>Загрузить</a>

                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            import sys<br>
                            d = {'0': 0}<br>
                            for elem in sys.stdin:<br>
                            &emsp;num, dur, *subs = elem.replace(';', ' ').split()<br>
                            &emsp;d[num] = max([d[i] for i in subs]) + int(dur)<br>
                            print(max(d.values()))
                            <br> <b>Ответ: 17.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>
                            В файле 22_1.xlsx содержится информация о совокупности N вычислительных процессов, которые могут выполняться параллельно или
                            последовательно. Будем говорить, что процесс B зависит от процесса A, если для выполнения процесса B необходимы результаты выполнения процесса A.
                            В этом случае процессы могут выполняться только последовательно.<br>
                            Информация о процессах представлена в файле в виде таблицы. В первой строке таблицы указан идентификатор процесса (ID),
                            во второй строке таблицы — время его выполнения в миллисекундах, в третьей строке перечислены с разделителем «;» ID процессов, от
                            которых зависит данный процесс. Если процесс является независимым, то в таблице указано значение 0.<br>
                            Определите минимальное время, через которое завершится выполнение всей совокупности процессов, при условии, что все
                            независимые друг от друга процессы могут выполняться параллельно.<br>
                            Типовой пример организации данных в файле:
                            <img src="{{ url_for('static', filename='zad1_22.png') }}" alt="Схема дорог" style="max-width: 500px; display: block; margin: 10px 0; ">     
                            В данном случае независимые процессы 1 и 2 могут выполняться параллельно, при этом процесс 1 завершится через 4 мс, а процесс 2 — через 3 мс с момента старта. Процесс 3
                            может начаться только после завершения обоих процессов 1 и 2, то есть через 4 мс после старта. Он длится 1 мс и закончится через 4 + 1 = 5 мс после старта. Выполнение
                            процесса 4 может начаться только после завершения процесса 3, то есть через 5 мс. Он длится 7 мс, так что минимальное время завершения
                            всех процессов равно 5 + 7 = 12 мс.
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=116443" style="text-align:center; display:block;" download>Загрузить</a>
                         </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Отсортируем данные в таблице так, чтобы все независимые процессы оказались в начале таблицы и любой процесс был расположен
                            после всех процессов, от которых он зависит. Также в таблицу добавим столбец «Время окончания процесса» и запишем туда длительности
                            независимых процессов.<br>
                            Далее рассчитаем время выполнения оставшихся процессов:<br>
                            f(3) = 3 + max(f(1), f(2)) = 3 + 6 = 9;<br>
                            f(5) = 4 + max(f(2), f(3)) = 4 + 9 = 13;<br>
                            f(6) = 9 + max(f(4), f(5)) = 9 + 13 = 22;<br>
                            f(8) = 5 + f(7) = 5 + 3 = 8;<br>
                            f(9) = 2 + f(6) = 2 + 22 = 24;<br>
                            f(10) = 6 + f(4) = 6 + 7 = 13;<br>
                            f(11) = 2 + max(f(5), f(6)) = 2 + 22 = 24;<br>
                            f(12) = 7 + max(f(7), f(8)) = 7 + 8 = 15;<br>
                            f(14) = 3 + f(5) = 3 + 13 = 16;<br>
                            f(15) = 8 + max(f(3), f(4)) = 8 + 9 = 17.
                            <br> <b>Ответ: 24.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>В файле 22_5.xlsx содержится информация о совокупности N вычислительных процессов, которые могут выполняться параллельно или последовательно.
                       Будем говорить, что процесс B зависит от процесса A, если для выполнения процесса B необходимы результаты выполнения процесса A. В этом случае
                       процессы могут выполняться только последовательно.<br>
                        Информация о процессах представлена в файле в виде таблицы. В первой строке таблицы указан идентификатор процесса (ID),
                        во второй строке таблицы — время его выполнения в миллисекундах, в третьей строке перечислены с разделителем «;» ID процессов,
                        от которых зависит данный процесс. Если процесс является независимым, то в таблице указано значение 0.<br>
                        Определите минимальное время, через которое завершится выполнение всей совокупности процессов, при условии,
                        что все независимые друг от друга процессы могут выполняться параллельно.<br>
                        Типовой пример организации данных в файле:<br>
                        <img src="{{ url_for('static', filename='zad1_22.png') }}" alt="Схема дорог" style="max-width: 500px; display: block; margin: 10px 0; ">
                        В данном случае независимые процессы 1 и 2 могут выполняться параллельно, при этом процесс 1 завершится через 4 мс, а процесс 2 — через 3 мс
                        с момента старта. Процесс 3 может начаться только после завершения обоих процессов 1 и 2, то есть через 4 мс после старта.
                        Он длится 1 мс и закончится через 4 + 1 = 5 мс после старта. Выполнение процесса 4 может начаться только после завершения процесса 3,
                        то есть через 5 мс. Он длится 7 мс, так что минимальное время завершения всех процессов равно 5 + 7 = 12 мс.
                        <a href="https://inf-ege.sdamgia.ru/get_file?id=116453" style="text-align:center; display:block;" download>Загрузить</a>

                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Отсортируем данные в таблице так, чтобы все независимые процессы оказались в начале таблицы и любой процесс был расположен после
                            всех процессов, от которых он зависит. Также в таблицу добавим столбец «Время окончания процесса» и запишем туда
                            длительности независимых процессов.<br>
                            Далее рассчитаем время выполнения оставшихся процессов:<br>
                            f(3) = 3 + f(1) = 3 + 5 = 8;<br>
                            f(4) = 7 + f(2) = 7 + 7 = 14;<br>
                            f(5) = 8 + f(4) = 8 + 14 = 22;<br>
                            f(6) = 2 + max(f(1), f(2)) = 2 + 7 = 9;<br>
                            f(7) = 4 + max(f(3), f(5)) = 4 + 22 = 26;<br>
                            f(9) = 9 + max(f(2), f(5)) = 9 + 22 = 31;<br>
                            f(12) = 3 + f(3) = 3 + 8 = 11;<br>
                            f(13) = 7 + max(f(5), f(6)) = 7 + 22 = 29;<br>
                            f(14) = 9 + max(f(2), f(8)) = 9 + 7 = 16;<br>
                            f(15) = 3 + max(f(1), f(9)) = 3 + 31 = 34.<br>
                            <b>Ответ: 34.</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>
                            В файле 22_7.xlsx содержится информация о совокупности N вычислительных процессов, которые могут выполняться параллельно или последовательно.
                            Будем говорить, что процесс B зависит от процесса A, если для выполнения процесса B необходимы результаты выполнения процесса A.
                            В этом случае процессы могут выполняться только последовательно.<br>
                            Информация о процессах представлена в файле в виде таблицы. В первой строке таблицы указан идентификатор процесса (ID), во второй строке таблицы
                            — время его выполнения в миллисекундах, в третьей строке перечислены с разделителем «;» ID процессов, от которых зависит данный процесс. Если
                            процесс является независимым, то в таблице указано значение 0.<br>
                            Определите минимальное время, через которое завершится выполнение всей совокупности процессов, при условии, что все независимые друг
                            от друга процессы могут выполняться параллельно.<br>
                            Типовой пример организации данных в файле:<br>
                            <img src="{{ url_for('static', filename='zad1_22.png') }}" alt="Схема дорог" style="max-width: 500px; display: block; margin: 10px 0; ">
                            В данном случае независимые процессы 1 и 2 могут выполняться параллельно, при этом процесс 1 завершится через 4 мс, а процесс 2 — через 3 мс
                            с момента старта. Процесс 3 может начаться только после завершения обоих процессов 1 и 2, то есть через 4 мс после старта. Он длится 1 мс и
                            закончится через 4 + 1 = 5 мс после старта. Выполнение процесса 4 может начаться только после завершения процесса 3, то есть через 5 мс.
                            Он длится 7 мс, так что минимальное время завершения всех процессов равно 5 + 7 = 12 мс.
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=116460" style="text-align:center; display:block;" download>Загрузить</a>

                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Отсортируем данные в таблице так, чтобы все независимые процессы оказались в начале таблицы и любой процесс был расположен после всех
                            процессов, от которых он зависит. Также в таблицу добавим столбец «Время окончания процесса» и запишем туда
                            длительности независимых процессов.<br>
                            Далее рассчитаем время выполнения оставшихся процессов:<br>
                            f(3) = 3 + f(1) = 3 + 4 = 7;<br>
                            f(4) = 7 + f(2) = 7 + 6 = 13;<br>
                            f(6) = 8 + max(f(3), f(4)) = 8 + 13 = 21;<br>
                            f(8) = 5 + f(5) = 5 + 4 = 9;<br>
                            f(9) = 3 + f(5) = 3 + 4 = 7;<br>
                            f(10) = 2 + f(3) = 2 + 7 = 9;<br>
                            f(11) = 5 + max(f(3), f(7)) = 5 + 7 = 12;<br>
                            f(12) = 3 + max(f(5), f(6)) = 3 + 21 = 24;<br>
                            f(13) = 6 + max(f(3), f(9)) = 6 + 7 = 13;<br>
                            f(15) = 7 + f(10) = 7 + 9 = 16.<br>
                            <b>Ответ: 24.</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_23')
def zad_23():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 23">
               <title>ЕГЭ. Задание № 23</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 23</h1>
                   <p>Оператор присваивания и ветвления. Перебор вариантов, построение дерева</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>
                            Исполнитель А16 преобразует число, записанное на экране.<br>
                            У исполнителя есть три команды, которым присвоены номера.<br>
                            1. <b>Прибавить 1.</b><br>
                            2. <b>Прибавить 2.</b><br>
                            3. <b>Умножить на 2.</b><br>
                            Первая из них увеличивает число на экране на 1, вторая увеличивает его на 2, третья умножает его на 2.<br>
                            Программа для исполнителя А16 — это последовательность команд.<br>
                            Сколько существует таких программ, которые исходное число 3 преобразуют в число 12 и при этом траектория вычислений программы содержит число 10?<br>
                            Траектория вычислений программы — это последовательность результатов выполнения всех команд программы. Например, для программы 132
                            при исходном числе 7 траектория будет состоять из чисел 8, 16, 18.
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            def f(x, y): <br>
                            &emsp;if x > y:<br>
                            &emsp;&emsp;return 0<br>
                            &emsp;if x == y:<br>
                            &emsp;&emsp;return 1<br>
                            &emsp;else:<br>
                            &emsp;&emsp;return f(x + 1, y) + f(x + 2, y) + f(x * 2, y)<br>
                            print(f(3, 10) * f(10, 12))
                            <br> <b>Ответ: 60.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>
                            Исполнитель Май17 преобразует число на экране.<br>
                            У исполнителя есть две команды, которым присвоены номера.<br>
                            1. <b>Прибавить 1.</b><br>
                            2. <b>Прибавить 3.</b><br>
                            Первая команда увеличивает число на экране на 1, вторая увеличивает его на 3. Программа для исполнителя Май17 — это последовательность команд.<br>
                            Сколько существует программ, для которых при исходном числе 1 результатом является число 17 и при этом траектория вычислений содержит число 9?
                            Траектория вычислений программы — это последовательность результатов выполнения всех команд программы. Например, для программы 121 при исходном
                            числе 7 траектория будет состоять из чисел 8, 11, 12.
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            def f(x, y):<br>
                            &emsp;if x > y:<br>
                            &emsp;&emsp;return 0<br>
                            &emsp;if x == y:<br>
                            &emsp;&emsp;return 1<br>
                            &emsp;else:<br>
                            &emsp;&emsp;return f(x + 1, y) + f(x + 3, y)<br>
                            print(f(1, 9) * f(9, 17))
                            <br> <b>Ответ: 169.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>
                            Исполнитель М17 преобразует число, записанное на экране.<br>
                            У исполнителя есть три команды, которым присвоены номера:<br>
                            1. <b>Прибавить 1.</b><br>
                            2. <b>Прибавить 2.</b><br>
                            3. <b>Умножить на 3.</b><br>
                            Первая из них увеличивает число на экране на 1, вторая увеличивает его на 2, третья умножает на 3.
                            Программа для исполнителя М17 — это последовательность команд. Сколько существует таких программ,
                            которые преобразуют исходное число 2 в число 12 и при этом траектория вычислений программы содержит числа 8 и 10?
                            Траектория должна содержать оба указанных числа.<br>
                            Траектория вычислений программы — это последовательность результатов выполнения всех команд программы.
                            Например, для программы 132 при исходном числе 7 траектория будет состоять из чисел 8, 24, 26.
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        def f(x, y):<br>
                        &emsp;if x > y:<br>
                        &emsp;&emsp;return 0<br>
                        &emsp;if x == y:<br>
                        &emsp;&emsp;return 1<br>
                        &emsp;else:<br>
                        &emsp;&emsp;return f(x + 1, y) + f(x + 2, y) + f(x * 3, y)<br>
                        print(f(2, 8) * f(8, 10) * f(10, 12))<br>
                        <b>Ответ: 60.</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>
                            Исполнитель ТР4 преобразует число на экране.<br>
                            У исполнителя есть две команды, которым присвоены номера.<br>
                            1. <b>Прибавить 1.</b><br>
                            2. <b>Умножить на 2.</b><br>
                            Первая команда увеличивает число на экране на 1, вторая умножает его на 2.<br>
                            Программа для исполнителя ТР4 — это последовательность команд.<br>
                            Сколько существует программ, которые преобразуют исходное число 3 в число 37 и при этом траектория вычислений содержит число 16 и не содержит числа 33?<br>
                            Траектория вычислений — это последовательность результатов выполнения всех команд программы. Например, для программы 212 при исходном числе 7
                            траектория будет состоять из чисел 14, 15, 30.
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            def f(x, y):<br>
                            &emsp;if x > y or x == 33:<br>
                            &emsp;&emsp;return 0<br>
                            &emsp;if x == y:<br>
                            &emsp;&emsp;return 1<br>
                            &emsp;else:<br>
                            &emsp;&emsp;return f(x + 1, y) + f(x * 2, y)<br>
                            print(f(3, 16) * f(16, 37))<br>
                            <b>Ответ: 22.</b></p>
                   </div>

                   <div class="attraction" id="zad5">
                       <h2>Задача 5</h2>
                       <p>
                           Исполнитель НечетМ преобразует число на экране.<br>
                           У исполнителя НечетМ две команды, которым присвоены номера.<br>
                            1. <b>Прибавь 1.</b><br>
                            2. <b>Сделай нечётное.</b><br>
                            Первая из этих команд увеличивает число x на экране на 1,
                            вторая переводит число x в число 2x + 1. Например, вторая команда переводит число 10 в число 21.
                            Программа для исполнителя НечетМ — это последовательность команд. Сколько существует таких программ, которые
                            число 1 преобразуют в число 27, причём траектория вычислений не содержит число 26? Траектория вычислений программы — это
                            последовательность результатов выполнения всех команд программы. Например, для программы 121 при исходном числе 7
                            траектория будет состоять из чисел 8, 17, 18.
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            def f(x, y):<br>
                            &emsp;if x > y or x == 26:<br>
                            &emsp;&emsp;return 0<br>
                            &emsp;if x == y:<br>
                            &emsp;&emsp;return 1<br>
                            &emsp;else:<br>
                            &emsp;&emsp;return f(x + 1, y) + f(x * 2 + 1, y)<br>
                            print(f(1,27))<br>
                            <b>Ответ: 13.</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_24')
def zad_24():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 24">
               <title>ЕГЭ. Задание № 24</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 24</h1>
                   <p>Обработка символьных строк</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>
                            Текстовый файл состоит не более чем из 106 символов X, Y и Z. Определите максимальное количество идущих подряд символов,
                            среди которых каждые два соседних различны.<br>
                            Для выполнения этого задания следует написать программу. Ниже приведён файл, который необходимо обработать с помощью данного алгоритма.
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie24/24_demo.txt" style="text-align:center; display:block;" download>Загрузить</a>

                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        f = open('24.txt').readline()<br>
                        k = 1<br>
                        m = 0<br>
                        for i in range(1, len(f)):<br>
                        &emsp;if f[i] != f[i-1]:<br>
                        &emsp;&emsp;k += 1<br>
                        &emsp;else:<br>
                        &emsp;&emsp;m = max(m, k)<br>
                        &emsp;&emsp;k = 1<br>
                        m = max(m, k)<br>
                        print(m)
                        <br><b>Ответ: 35.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>
                            Текстовый файл состоит не более чем из 106 символов X, Y и Z. Определите длину самой длинной последовательности, состоящей из символов X.
                            Хотя бы один символ X находится в последовательности.<br>
                            Для выполнения этого задания следует написать программу. Ниже приведён файл, который необходимо обработать с помощью данного алгоритма.
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie24/24_demo.txt" style="text-align:center; display:block;" download>Загрузить</a>
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            f = open('24_demo.txt')<br>
                            s = f.read()<br>
                            s1 = 'X'<br>
                            while s1 in s:<br>
                            &emsp;s1 += 'X'<br>
                            print(len(s1) - 1)
                            <br> <b>Ответ: 19.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>
                            Текстовый файл состоит не более чем из 106 символов X, Y и Z. Определите длину самой длинной последовательности, состоящей из символов Y.
                            Хотя бы один символ Y находится в последовательности.<br>
                            Для выполнения этого задания следует написать программу. Ниже приведён файл, который необходимо обработать с помощью данного алгоритма.
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie24/24_demo.txt" style="text-align:center; display:block;" download>Загрузить</a>

                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        f = open('24.txt').readline()<br>
                        k = 1<br>
                        m = 1<br>
                        for i in range(len(f)-1):<br>
                        &emsp;if f[i] == 'Y' and f[i+1] == 'Y':<br>
                        &emsp;&emsp;k += 1<br>
                        &emsp;&emsp;m = max(m, k)<br>
                        &emsp;else: k = 1<br>
                        print(m)<br>
                        <b>Ответ: 10.</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>
                            Текстовый файл состоит не более чем из 106 символов A, B и C. Определите максимальное количество идущих подряд символов C.<br>
                            Для выполнения этого задания следует написать программу. Ниже приведён файл, который необходимо обработать с помощью данного алгоритма.
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie24/zadanie24_1.txt" style="text-align:center; display:block;" download>Загрузить</a>
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            f = open('24.txt').readline()<br>
                            k = 1<br>
                            m = 1<br>
                            for i in range(len(f)-1):<br>
                            &emsp;if f[i] == 'C' and f[i+1] == 'C':<br>
                            &emsp;&emsp;k += 1<br>
                            &emsp;&emsp;m = max(m, k)<br>
                            &emsp;else: k = 1<br>
                            print(m)<br>
                            <b>Ответ: 1.</b></p>
                   </div>

                   <div class="attraction" id="zad5">
                       <h2>Задача 5</h2>
                       <p>
                           Текстовый файл состоит не более чем из 106 символов A, B и C. Определите максимальную длину цепочки вида ABABAB... (составленной из фрагментов
                           AB, последний фрагмент может быть неполным).<br>
                           Для выполнения этого задания следует написать программу. Ниже приведён файл, который необходимо обработать с помощью данного алгоритма.
                           <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie24/zadanie24_1.txt" style="text-align:center; display:block;" download>Загрузить</a>
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            f = open('24.txt').readline()<br>
                            k = m = 0<br>
                            for i in range(len(f)):<br>
                            &emsp;if (f[i] == 'A' and k%2 == 0) or (f[i] == 'B' and k%2 == 1):<br>
                            &emsp;&emsp;k += 1<br>
                            &emsp;&emsp;m = max(m, k)<br>
                            &emsp;elif f[i] == 'A': k = 1<br>
                            &emsp;else: k = 0<br>
                            print(m)<br>
                            <b>Ответ: 24.</b></p>
                   </div>

                    <div class="attraction" id="zad6">
                       <h2>Задача 6</h2>
                       <p>
                            Текстовый файл состоит не более чем из 106 символов L, D и R. Определите длину самой длинной последовательности, состоящей из символов L.
                            Хотя бы один символ L находится в последовательности.<br>
                            Для выполнения этого задания следует написать программу. Ниже приведён файл, который необходимо обработать с помощью данного алгоритма.
                           <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie24/zadanie24_2.txt" style="text-align:center; display:block;" download>Загрузить</a>
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            f = open('24.txt').readline()<br>
                            k = 1<br>
                            m = 1<br>
                            for i in range(len(f)-1):<br>
                            &emsp;if f[i] == 'L' and f[i+1] == 'L':<br>
                            &emsp;&emsp;k += 1<br>
                            &emsp;&emsp;m = max(m, k)<br>
                            &emsp;else: k = 1<br>
                            print(m)<br>
                            <b>Ответ: 7.</b></p>
                   </div>



                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_2')
def zad_2():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 2">
               <title>ЕГЭ. Задание № 2</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 2</h1>
                   <p>Построение таблиц истинности логических выражений</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>
                            Логическая функция F задаётся выражением (x ∨ y) → (z ≡ x).<br>
                            Дан частично заполненный фрагмент, содержащий <b>неповторяющиеся</b> строки таблицы истинности функции F.<br>
                            Определите, какому столбцу таблицы истинности соответствует каждая из переменных x, y, z.
                            <img src="{{ url_for('static', filename='zad1_2.png') }}" alt="Схема дорог" style="max-width: 450px; display: block; margin: 10px 0; ">
                            В ответе напишите буквы x, y, z в том порядке, в котором идут соответствующие им столбцы (сначала — буква, соответствующая первому столбцу;
                            затем — буква, соответствующая второму столбцу, и т.д.). Буквы в ответе пишите подряд, никаких разделителей между буквами ставить не нужно.

                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        print("x y z")<br>
                        for x in range(0, 2):<br>
                        &emsp;for y in range(0, 2):<br>
                        &emsp;&emsp;for z in range(0, 2):<br>
                        &emsp;&emsp;&emsp;if not((x or y) <= (z == x)):<br>
                        &emsp;&emsp;&emsp;&emsp;print(x, y, z)
                        <br><b>Ответ: xzy.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>
                            Логическая функция F задаётся выражением (x ≡ z ) ∨ (x → (y ∧ z)).<br>
                            Дан частично заполненный фрагмент, содержащий <b>неповторяющиеся</b> строки таблицы истинности функции F.<br>
                            Определите, какому столбцу таблицы истинности соответствует каждая из переменных x, y, z.
                            <img src="{{ url_for('static', filename='zad2_2.png') }}" alt="Схема дорог" style="max-width: 450px; display: block; margin: 10px 0; ">
                            В ответе напишите буквы x, y, z в том порядке, в котором идут соответствующие им столбцы (сначала — буква, соответствующая первому столбцу;
                            затем — буква, соответствующая второму столбцу, и т.д.). Буквы в ответе пишите подряд, никаких разделителей между буквами ставить не нужно.
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            print("x y z")<br>
                            for x in range(0, 2):<br>
                            &emsp;for y in range(0, 2):<br>
                            &emsp;&emsp;for z in range(0, 2):<br>
                            &emsp;&emsp;&emsp;if not((x == z) or (x <= (y and z))):<br>
                            &emsp;&emsp;&emsp;&emsp;print(x, y, z)
                            <br> <b>Ответ: yzx.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>
                            Логическая функция F задаётся выражением (x ≡ y ) ∨ ((y ∨ z) → x).<br>
                            Дан частично заполненный фрагмент, содержащий <b>неповторяющиеся</b> строки таблицы истинности функции F.<br>
                            Определите, какому столбцу таблицы истинности соответствует каждая из переменных x, y, z.
                            <img src="{{ url_for('static', filename='zad3_2.png') }}" alt="Схема дорог" style="max-width: 450px; display: block; margin: 10px 0; ">
                            В ответе напишите буквы x, y, z в том порядке, в котором идут соответствующие им столбцы (сначала — буква, соответствующая первому столбцу;
                            затем — буква, соответствующая второму столбцу, и т.д.). Буквы в ответе пишите подряд, никаких разделителей между буквами ставить не нужно.

                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        print("x y z")<br>
                        for x in range(0, 2):<br>
                        &emsp;for y in range(0, 2):<br>
                        &emsp;&emsp;for z in range(0, 2):<br>
                        &emsp;&emsp;&emsp;if not((x == y) or ((y or z) <= x)):<br>
                        &emsp;&emsp;&emsp;&emsp;print(x, y, z)<br>
                        <b>Ответ: xzy.</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>
                            Логическая функция F задаётся выражением (x ∧ ¬y) ∨ (y ≡ z) ∨ ¬w. На рисунке приведён фрагмент таблицы истинности функции F,
                            содержащий все наборы аргументов, при которых функция F ложна. Определите, какому столбцу таблицы истинности функции F соответствует
                            каждая из переменных w, x, y, z. Все строки в представленном фрагменте разные.
                            <img src="{{ url_for('static', filename='zad4_2.png') }}" alt="Схема дорог" style="max-width: 450px; display: block; margin: 10px 0; ">
                            В ответе напишите буквы w, x, y, z в том порядке, в котором идут соответствующие им столбцы (без разделителей).
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            print("x y z w")<br>
                            for x in range(0, 2):<br>
                            &emsp;for y in range(0, 2):<br>
                            &emsp;&emsp;for z in range(0, 2):<br>
                            &emsp;&emsp;&emsp;for w in range(0, 2):<br>
                            &emsp;&emsp;&emsp;&emsp;if not((x and not(y)) or (y == z)  or not(w)):<br>
                            &emsp;&emsp;&emsp;&emsp;&emsp;print(x, y, z, w)<br>
                            <b>Ответ: wzyx.</b></p>
                   </div>

                   <div class="attraction" id="zad5">
                       <h2>Задача 5</h2>
                       <p>
                            Логическая функция F задаётся выражением ((x → y ) ∧ (y → w)) ∨ (z ≡ ( x ∨ y)).<br>
                            Дан частично заполненный фрагмент, содержащий <b>неповторяющиеся</b> строки таблицы истинности функции F.<br>
                            Определите, какому столбцу таблицы истинности соответствует каждая из переменных x, y, z, w.
                            <img src="{{ url_for('static', filename='zad5_2.png') }}" alt="Схема дорог" style="max-width: 450px; display: block; margin: 10px 0; ">
                            В ответе напишите буквы x, y, z, w в том порядке, в котором идут соответствующие им столбцы (сначала — буква, соответствующая первому
                            столбцу; затем — буква, соответствующая второму столбцу, и т.д.). Буквы в ответе пишите подряд, никаких разделителей между буквами
                            ставить не нужно.
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            print("x y z w")<br>
                            for x in range(0, 2):<br>
                            &emsp;for y in range(0, 2):<br>
                            &emsp;&emsp;for z in range(0, 2):<br>
                            &emsp;&emsp;&emsp;for w in range(0, 2):<br>
                            &emsp;&emsp;&emsp;&emsp;if not(((x <= y) and (y <= w)) or (z == (x or y))):<br>
                            &emsp;&emsp;&emsp;&emsp;&emsp;print(x, y, z, w)<br>
                            <b>Ответ: ywzx.</b></p>
                   </div>

                    <div class="attraction" id="zad6">
                       <h2>Задача 6</h2>
                       <p>
                            Логическая функция F задаётся выражением (x → y) ∧ (y ≡ ¬z) ∧ (z ∨ w). На рисунке приведён частично заполненный фрагмент таблицы истинности
                            функции F, содержащий неповторяющиеся строки. Определите, какому столбцу таблицы истинности функции F соответствует каждая
                            из переменных x, y, z, w.
                            <img src="{{ url_for('static', filename='zad6_2.png') }}" alt="Схема дорог" style="max-width: 450px; display: block; margin: 10px 0; ">
                            В ответе напишите буквы x, y, z, w в том порядке, в котором идут соответствующие им столбцы. Буквы в ответе пишите подряд, никаких разделителей между буквами ставить не нужно.
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            print("x y z w")<br>
                            for x in range(0, 2):<br>
                            &emsp;for y in range(0, 2):<br>
                            &emsp;&emsp;for z in range(0, 2):<br>
                            &emsp;&emsp;&emsp;for w in range(0, 2):<br>
                            &emsp;&emsp;&emsp;&emsp;if (not(x) or y) and (y == (not(z))) and (z or w):<br>
                            &emsp;&emsp;&emsp;&emsp;&emsp;print(x, y, z, w)<br>
                            <b>Ответ: ywzx.</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_10')
def zad_10():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 10">
               <title>ЕГЭ. Задание № 10</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 10</h1>
                   <p>Поиск символов в текстовом редакторе</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>
                            С помощью текстового редактора определите, сколько раз, не считая сносок, встречается слово «долг» или «Долг» в тексте романа в стихах
                            А.С.Пушкина «Евгений Онегин». Другие формы слова «долг», такие как «долги», «долгами» и т.д., учитывать не следует. В ответе укажите только число.
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=70674" style="text-align:center; display:block;" download>Загрузить</a>
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        Воспользуемся поисковыми средствами текстового редактора. В строке поиска последовательно будем вводить сначала «долг», потом «Долг».
                        Подсчитав общее количество результатов, получаем ответ — 1.
                        <br><b>Ответ: 1.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>
                            С помощью текстового редактора определите, сколько раз, не считая сносок, встречается слово «ты» или «Ты» в тексте романа в стихах А.С.Пушкина
                            «Евгений Онегин». Другие формы слова «ты», такие как «твой» и т.д., учитывать не следует. В ответе укажите только число.
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie10/10_demo.docx" style="text-align:center; display:block;" download>Загрузить</a>
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Воспользуемся поисковыми средствами текстового редактора. В строке поиска введем сначала « ты», потом «Ты ». Подсчитав общее количество
                            результатов и исключив лишние, получаем ответ — 2.
                            <br> <b>Ответ: 2.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>
                            С помощью текстового редактора определите, сколько раз, не считая сносок, встречается слово «свет» или «Свет» в тексте романа в стихах
                            А.С.Пушкина «Евгений Онегин». Другие формы слова «свет», такие как «светло», «светает» и т.д., учитывать не следует.
                            В ответе укажите только число.
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie10/10_demo.docx" style="text-align:center; display:block;" download>Загрузить</a>

                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        Воспользуемся поисковыми средствами текстового редактора. В строке поиска введем слово «свет». Подсчитав общее количество результатов, получаем ответ — 4.<br>
                        <b>Ответ: 4.</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>
                            Определите, сколько раз в тексте произведения А.С.Пушкина «Капитанская дочка» встречается имя Емельян в любом падеже.
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=78274" style="text-align:center; display:block;" download>Загрузить</a>
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Воспользуемся поисковыми средствами текстового редактора. В строке введём слово «Емельян». Текстовый редактор отобразит 3 позиции,<br>
                            однако аннотация не входит в текст произведения, получаем ответ — 2.
                            <br><b>Ответ: 2.</b></p>
                   </div>

                   <div class="attraction" id="zad5">
                       <h2>Задача 5</h2>
                       <p>
                            С помощью текстового редактора определите, сколько раз, не считая сносок, встречается слово «всё» или «Всё» в тексте романа в стихах
                            А.С.Пушкина «Евгений Онегин». Другие формы слова «всё» учитывать не следует. В ответе укажите только число.
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie10/10_demo.docx" style="text-align:center; display:block;" download>Загрузить</a>
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Воспользуемся поисковыми средствами текстового редактора. В строке поиска введем слово «всё». Подсчитав общее количество результатов, получаем ответ — 6.
                            <br><b>Ответ: 6.</b></p>
                   </div>

                    <div class="attraction" id="zad6">
                       <h2>Задача 6</h2>
                       <p>
                            Определите, сколько раз, не считая сносок, в тексте произведения А.С.Пушкина «Капитанская дочка» встречается слово «Москва» в любом падеже.
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=94989" style="text-align:center; display:block;" download>Загрузить</a>
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Воспользуемся поисковыми средствами текстового редактора. В строке введём «Москв». Подсчитав общее количество результатов и исключив лишние, получаем ответ — 6.
                            <br><b>Ответ: 6.</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_9')
def zad_9():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 9">
               <title>ЕГЭ. Задание № 9</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 9</h1>
                   <p>Работа с таблицами</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>
                            Откройте файл электронной таблицы, содержащей в каждой строке три натуральных числа.
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=93954" style="text-align:center; display:block;" download>Загрузить</a>
                            Выясните, какое количество троек чисел может являться сторонами треугольника, то есть удовлетворяет неравенству треугольника. В ответе запишите только число.
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        cnt = 0<br>
                        f = open('9.csv')<br>
                        for s in f:<br>
                        &emsp;a = list(map(int,s.split(';')))<br>
                        &emsp;a.sort()<br>
                        &emsp;if a[0] + a[1] > a[2]:<br>
                        &emsp;&emsp;cnt+=1<br>
                        print(cnt)
                        <br><b>Ответ: 2453.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>
                            Откройте файл электронной таблицы, содержащей в каждой строке три натуральных числа.
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=94988" style="text-align:center; display:block;" download>Загрузить</a>
                            Определите, сколько среди заданных троек чисел таких, которые могут быть сторонами остроугольного треугольника.
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            cnt = 0<br>
                            f = open('09.csv')<br>
                            for s in f:<br>
                            &emsp;a = list(map(int,s.split(';')))<br>
                            &emsp;a.sort()<br>
                            &emsp;if a[0]**2 + a[1]**2 > a[2]**2:<br>
                            &emsp;&emsp;cnt+=1<br>
                            print(cnt)
                            <br> <b>Ответ: 1074.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>
                            В каждой строке электронной таблицы записаны три натуральных числа, задающих длины трёх взаимно перпендикулярных рёбер прямоугольного
                            параллелепипеда. Определите, сколько в таблице троек, для которых у заданного ими параллелепипеда для любых трёх граней с общей вершиной
                            сумма площадей двух из них больше площади третьей.
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=99351" style="text-align:center; display:block;" download>Загрузить</a>

                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        cnt = 0<br>
                        f = open('9.csv')<br>
                        for s in f:<br>
                        &emsp;a = list(map(int,s.split(';')))<br>
                        &emsp;a.sort()<br>
                        &emsp;if a[0]*a[2] + a[0]*a[1] > a[1]*a[2]:<br>
                        &emsp;&emsp;cnt += 1<br>
                        print(cnt)<br>
                        <b>Ответ: 1878.</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>
                            В каждой строке электронной таблицы записаны шесть натуральных чисел. Определите, сколько в таблице строк, для
                            которых выполнены следующие условия:<br>
                            — в строке встречается ровно четыре различных числа; два из них по два раза, два — по одному;<br>
                            — сумма повторяющихся чисел (без учёта повторений, то есть каждое число входит в сумму один раз) меньше суммы неповторяющихся.<br>
                            В ответе запишите число — количество строк, для которых выполнены эти условия.
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=117737" style="text-align:center; display:block;" download>Загрузить</a>
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            f = open('09.txt')<br>
                            count = 0<br>
                            for i in f:<br>
                            &emsp;l = [int(x) for x in i.split()]<br>
                            &emsp;repeat = [x for x in l if l.count(x) == 2]<br>
                            &emsp;nonrepeat = [x for x in l if l.count(x) == 1]<br>
                            &emsp;if len(repeat) == 4 and len(nonrepeat) == 2 and sum(repeat) // 2 < sum(nonrepeat):<br>
                            &emsp;&emsp;count += 1<br>
                            print(count)
                            <br><b>Ответ: 351.</b></p>
                   </div>

                   <div class="attraction" id="zad5">
                       <h2>Задача 5</h2>
                       <p>
                            Откройте файл электронной таблицы, содержащей в каждой строке шесть натуральных чисел.
                            Определите количество строк таблицы, содержащих числа, для которых выполнены оба условия:<br>
                            — в строке есть только два равных числа, остальные 4 различны;<br>
                            — среднее арифметическое повторяющихся чисел меньше, чем среднее арифметическое остальных чисел строки.<br>
                            В ответе запишите только число.
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=140911" style="text-align:center; display:block;" download>Загрузить</a>
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            count = 0<br>
                            for s in open('9.txt'):<br>
                            &emsp;M = sorted([int(x) for x in s.split()])<br>
                            &emsp;if len(set(M)) == 5:<br>
                            &emsp;&emsp;copied = sum(M) - sum(set(M))<br>
                            &emsp;&emsp;if copied < (sum(M) - copied*2) / 4:<br>
                            &emsp;&emsp;&emsp;count += 1<br>
                            print(count)
                            <br><b>Ответ: 1483.</b></p>
                   </div>

                    <div class="attraction" id="zad6">
                       <h2>Задача 6</h2>
                       <p>
                            Откройте файл электронной таблицы, содержащей в каждой строке шесть натуральных чисел.<br>
                            Определите количество строк таблицы, для чисел которых одновременно выполнены все следующие условия:<br>
                            — в строке есть повторяющиеся числа;<br>
                            — максимальное число в строке не повторяется;<br>
                            — сумма всех повторяющихся чисел в строке меньше максимального числа этой строки. При подсчёте суммы
                            повторяющихся чисел каждое число учитывается столько раз, сколько оно встречается.<br>
                            В ответе запишите число — количество строк, удовлетворяющих заданным условиям.
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=154104" style="text-align:center; display:block;" download>Загрузить</a>
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            f = open('9.txt')<br>
                            cnt = 0<br>
                            for s in f:<br>
                                &emsp;a = list(map(int, s.split()))<br>
                                &emsp;if len(set(a)) != len(a):<br>
                                    &emsp;&emsp;if a.count(max(a)) == 1:<br>
                                        &emsp;&emsp;&emsp;suma = 0<br>
                                        &emsp;&emsp;&emsp;for i in range (0,len(a)):<br>
                                            &emsp;&emsp;&emsp;&emsp;if a.count(a[i]) > 1:<br>
                                                &emsp;&emsp;&emsp;&emsp;&emsp;suma += a[i]<br>
                                        &emsp;&emsp;&emsp;if suma < max(a):<br>
                                            &emsp;&emsp;&emsp;&emsp;cnt += 1<br>
                            print(cnt)
                            <br><b>Ответ: 884.</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_17')
def zad_17():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 17">
               <title>ЕГЭ. Задание № 17</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 17</h1>
                   <p>Обработки числовой последовательности</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>
                            В файле содержится последовательность целых чисел. Элементы последовательности могут принимать целые значения от −10000 до 10000 включительно.
                            Определите и запишите в ответе сначала количество пар элементов последовательности, в которых хотя бы одно число делится на 3, затем
                            максимальную из сумм элементов таких пар. В данной задаче под парой подразумевается два идущих подряд элемента последовательности.
                            Например, для последовательности из пяти элементов: 6; 2; 9; –3; 6 — ответ 4 11.
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=91146" style="text-align:center; display:block;" download>Загрузить</a>
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        count = 0<br>
                        m = -20001<br>
                        f = open('17.txt')<br>
                        l = [int(i) for i in f]<br>
                        for i in range(len(l) - 1):<br>
                        &emsp;if (l[i] % 3 == 0) or (l[i + 1] % 3 == 0):<br>
                        &emsp;&emsp;count += 1<br>
                        &emsp;&emsp;m = max(m, l[i]+ l[i + 1])<br>
                        print(count, m)
                        <br><b>Ответ: 2802 1990.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>
                            В файле содержится последовательность из 10000 натуральных чисел. Каждое число не превышает 10000. Определите и запишите в ответе
                            сначала количество пар элементов последовательности, у которых различные остатки от деления на d = 160 и хотя бы одно из
                            чисел делится на p = 7, затем максимальную из сумм элементов таких пар. В данной задаче под парой подразумевается два различных
                            элемента последовательности. Порядок элементов в паре не важен.<br>
                            Пример входных данных:<br>
                            168<br>
                            7<br>
                            320<br>
                            328<br>
                            Пример выходных данных для приведённого выше примера входных данных:<br>
                            4 488<br>
                            <i>Пояснение</i>. Из 4 чисел можно составить 6 пар. В данном случае условиям удовлетворяют пары: 168 и 320, 168 и 7, 320 и 7, 328 и 7.
                            Максимальную сумму дает пара 168 и 320 — 488.
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=91147" style="text-align:center; display:block;" download>Загрузить</a>
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            f = open('17.txt')<br>
                            a = [int(i) for i in f]<br>
                            s = 0<br>
                            mx = 0<br>
                            for i in range(len(a) - 1):<br>
                            &emsp;for j in range(i + 1, len(a)):<br>
                            &emsp;&emsp;if (a[i] % 160 != a[j] % 160) and ((a[i] % 7 == 0) or (a[j] % 7 == 0)):<br>
                            &emsp;&emsp;&emsp;s += 1<br>
                            &emsp;&emsp;&emsp;mx = max(mx, a[i] + a[j])<br>
                            print(s, mx)<br>
                            <br> <b>Ответ: 12749665 19989.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>
                            В файле содержится последовательность из 10000 целых положительных чисел. Каждое число не превышает 10000. Определите и запишите в
                            ответе сначала количество пар элементов последовательности, разность которых четна и хотя бы одно из чисел делится на 31, затем
                            максимальную из сумм элементов таких пар. В данной задаче под парой подразумевается два различных элемента последовательности.
                            Порядок элементов в паре не важен.
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=91230" style="text-align:center; display:block;" download>Загрузить</a>

                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        count = m = 0<br>
                        f = open('17.txt')<br>
                        l = [int(i) for i in f]<br>
                        for i in range(len(l) - 1):<br>
                        &emsp;for j in range(i + 1, len(l)):<br>
                        &emsp;&emsp;if (l[i] - l[j]) % 2 == 0 and (l[i] % 31 == 0 or l[j] % 31 == 0):<br>
                        &emsp;&emsp;&emsp;count += 1<br>
                        &emsp;&emsp;&emsp;m = max(m, l[i] + l[j])<br>
                        print(count, m)<br>
                        <b>Ответ: 1569269 19982.</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>
                            В файле содержится последовательность из 10000 целых положительных чисел. Каждое число не превышает 10000. Определите и запишите в ответе
                            сначала количество пар элементов последовательности, разность которых четна и хотя бы одно из чисел делится на 19, затем максимальную
                            из сумм элементов таких пар. В данной задаче под парой подразумевается два различных элемента последовательности. Порядок элементов в паре не важен.
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=91229" style="text-align:center; display:block;" download>Загрузить</a>
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            count = m = 0<br>
                            f = open('17.txt')<br>
                            l = [int(i) for i in f]<br>
                            for i in range(len(l) - 1):<br>
                                &emsp;for j in range(i + 1, len(l)):<br>
                                    &emsp;&emsp;if (l[i] - l[j]) % 2 == 0 and (l[i] % 19 == 0 or l[j] % 19 == 0):<br>
                                        &emsp;&emsp;&emsp;count += 1<br>
                                        &emsp;&emsp;&emsp;m = max(m, l[i] + l[j])<br>
                            print(count, m)
                            <br><b>Ответ: 2551262 19994.</b></p>
                   </div>

                   <div class="attraction" id="zad5">
                       <h2>Задача 5</h2>
                       <p>
                            Файл содержит последовательность целых чисел, по модулю не превышающих 10000. Назовём парой два идущих подряд элемента последовательности.
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=122548" style="text-align:center; display:block;" download>Загрузить</a>
                            Определите количество таких пар, в которых запись меньшего элемента заканчивается цифрой 3, а сумма квадратов элементов пары меньше,
                            чем квадрат наименьшего из элементов последовательности, запись которых заканчивается цифрой 3. В ответе запишите два числа: сначала
                            количество найденных пар, затем максимальную сумму квадратов элементов этих пар.

                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            M = [int(x) for x in open('17.txt')]<br>
                            D = [x for x in M if str(x)[-1] == '3']<br>
                            R = []<br>
                            for i in range(len(M)-1):<br>
                                &emsp;x, y = M[i], M[i+1]<br>
                                &emsp;if str(min(x, y))[-1] == '3':<br>
                                    &emsp;&emsp;if (x ** 2 + y ** 2) < min(D) ** 2:<br>
                                        &emsp;&emsp;&emsp;R.append(x ** 2 + y ** 2)<br>
                            print(len(R), max(R))
                            <br><b>Ответ: 355 99033293.</b></p>
                   </div>

                    <div class="attraction" id="zad6">
                       <h2>Задача 6</h2>
                       <p>
                            Файл содержит последовательность целых чисел, по модулю не превышающих 10000. Назовём парой два идущих подряд элемента последовательности.
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=130230" style="text-align:center; display:block;" download>Загрузить</a>
                            Определите количество пар, для которых выполняются следующие условия:<br>
                            — запись элементов пары заканчивается одной и той же цифрой;<br>
                            — ровно один элемент из пары делится без остатка на 3;<br>
                            — сумма квадратов элементов пары не превышает квадрат наименьшего из элементов последовательности, запись которых заканчивается цифрой 3.<br><br>
                            В ответе запишите два числа: сначала количество найденных пар, затем максимальную величину суммы квадратов элементов этих пар.
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            f = open('17.txt')<br>
                            b = [int(i) for i in f]<br>
                            c = [x for x in b if abs(x) % 10 == 3]<br>
                            min1 = min(c)**2<br>
                            b = [abs(x) for x in b]<br>
                            max1,n = 0,0<br>
                            for j in range(0,len(b)-1):<br>
                            &emsp;if (b[j] % 10 == b[j + 1] % 10) and (((b[j] % 3 == 0) and (b[j + 1] % 3 != 0)) or ((b[j+1] % 3 == 0) and (b[j] % 3 != 0))) and (b[j + 1]**2 + b[j]**2 <= min1):<br>
                            &emsp;&emsp;n += 1<br>
                            &emsp;&emsp;max1 = max(max1,b[j]**2+b[j+1]**2)<br>
                            print(n,'',max1)
                            <br><b>Ответ: 172 99446482.</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_18')
def zad_18():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 18">
               <title>ЕГЭ. Задание № 18</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 18</h1>
                   <p>Робот-сборщик монет</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>
                            Квадрат разлинован на N×N клеток (1 < N < 17). Исполнитель Робот может перемещаться по клеткам, выполняя за одно перемещение одну
                            из двух команд: вправо или вниз. По команде вправо Робот перемещается в соседнюю правую клетку, по команде вниз — в соседнюю нижнюю.
                            При попытке выхода за границу квадрата Робот разрушается. Перед каждым запуском Робота в каждой клетке квадрата лежит монета достоинством
                            от 1 до 100. Посетив клетку, Робот забирает монету с собой; это также относится к начальной и конечной клетке маршрута Робота.
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie18/18_demo.xlsx" style="text-align:center; display:block;" download>Загрузить</a>
                            Откройте файл. Определите максимальную и минимальную денежную сумму, которую может собрать Робот, пройдя из левой верхней клетки в правую
                            нижнюю. В ответ запишите два числа друг за другом без разделительных знаков — сначала максимальную сумму, затем минимальную.<br>
                            Исходные данные представляют собой электронную таблицу размером N×N, каждая ячейка которой соответствует клетке квадрата.<br>
                            <i>Пример входных данных:</i>
                            <img src="{{ url_for('static', filename='zad1_18.png') }}" alt="Схема дорог" style="max-width: 450px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                            Для указанных входных данных ответом должна быть пара чисел 41 и 22.

                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        Сначала найдём максимальную денежную сумму. Для этого найдём максимальную денежную сумму для каждой ячейки таблицы. Для каждой ячейки верхней
                        строки это будет сумма всех ячеек слева от текущей. Для каждой ячейки левого столбца это будет сумма всех ячеек сверху от текущей. В ячейку L1
                        запишем формулу =СУММ($A$1:A1). Скопируем эту формулу во все ячейки в диапазоне M1:U1 и в диапазоне L2:L10. Для остальных ячеек будем сравнивать
                        значение ячейки слева и значение ячейки сверху и присваивать текущей ячейке значение суммы той ячейки, в которой значение больше, и текущей ячейки.
                        В M2 запишем формулу =ЕСЛИ(L2>M1;L2+B2;M1+B2) и скопируем эту формулу во все ячейки диапазона M2:U10. Таким образом, в ячейке U10 получим значение
                        максимальной денежной суммы — 1204.<br>
                        Аналогичным образом найдём значение минимальной денежной суммы. Ячейки диапазонов L1:L10 и M1:U1 заполняются также, как при поиске
                        максимальной денежной суммы. В M2 запишем формулу =ЕСЛИ(L2 < M1;L2+B2;M1+B2) и скопируем эту формулу во все ячейки диапазона M2:U10.
                        Таким образом, в ячейке U10 получим значение минимальной денежной суммы — 502.
                        <br><b>Ответ: 1204502.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>
                            Квадрат разлинован на N×N клеток (1 < N < 17). Исполнитель Робот может перемещаться по клеткам, выполняя за одно перемещение одну из
                            двух команд: вправо или вверх. По команде вправо Робот перемещается в соседнюю правую клетку, по команде вверх — в соседнюю верхнюю.
                            При попытке выхода за границу квадрата Робот разрушается. Перед каждым запуском Робота в каждой клетке квадрата лежит монета достоинством
                            от 1 до 100. Посетив клетку, Робот забирает монету с собой; это также относится к начальной и конечной клетке маршрута Робота.
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie18/18_demo.xlsx" style="text-align:center; display:block;" download>Загрузить</a>
                            Откройте файл. Определите максимальную и минимальную денежную сумму, которую может собрать Робот, пройдя из левой нижней клетки в правую
                            верхнюю. В ответ запишите два числа друг за другом без разделительных знаков — сначала максимальную сумму, затем минимальную.<br>
                            Исходные данные представляют собой электронную таблицу размером N×N, каждая ячейка которой соответствует клетке квадрата.<br>
                            <i>Пример входных данных:</i>
                            <img src="{{ url_for('static', filename='zad1_18.png') }}" alt="Схема дорог" style="max-width: 450px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                            Для указанных входных данных ответом должна быть пара чисел 35 и 15.

                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Для поиска максимального значения будем работать с областью А13:J22, так как при расчетах будем использовать исходные значения монет в каждой
                            клетке. В ячейку А22 напишем значение =A10. Для каждой ячейки левого столбца это будет сумма всех ячеек ниже от текущей. Внесем в ячейку
                            А21 формулу =A9+A22 и скопируем за маркер вверх до ячейки A13. Далее в ячейку B22 вставим формулу =B10+МАКС(A22;B23) и скопируем за маркер
                            в ячейки B13:J22. Значение в ячейке J13 будет максимальной денежной суммой, которую сможет собрать Робот, — 1133.<br>
                            Аналогичным образом найдём значение минимальной денежной суммы. Вместо функции МАКС в диапазоне ячеек B13:J22 напишем функцию МИН.
                            В таком случае значение в ячейке J13 будет минимальной денежной суммой, которую сможет собрать Робот, — 522.
                            <br> <b>Ответ: 1133522.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>
                            Квадрат разлинован на N×N клеток (1 < N < 17). Исполнитель Робот может перемещаться по клеткам, выполняя за одно перемещение одну из двух
                            команд: вправо или вниз. По команде вправо Робот перемещается в соседнюю правую клетку, по команде вниз — в соседнюю нижнюю. При попытке
                            выхода за границу квадрата Робот разрушается. Перед каждым запуском Робота в каждой клетке квадрата лежит монета достоинством от 1 до 100.
                            Посетив клетку, Робот забирает монету с собой; это также относится к начальной и конечной клетке маршрута Робота.
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie18/zadanie18_1.xlsx" style="text-align:center; display:block;" download>Загрузить</a>
                            Откройте файл. Определите максимальную и минимальную денежную сумму, которую может собрать Робот, пройдя из левой верхней клетки в правую
                            нижнюю. В ответ запишите два числа друг за другом без разделительных знаков — сначала максимальную сумму, затем минимальную.<br>
                            Исходные данные представляют собой электронную таблицу размером N×N, каждая ячейка которой соответствует клетке квадрата.<br>
                            <i>Пример входных данных:</i>
                            <img src="{{ url_for('static', filename='zad1_18.png') }}" alt="Схема дорог" style="max-width: 450px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                            Для указанных входных данных ответом должна быть пара чисел 41 и 22.

                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        Для поиска максимального значения будем работать с областью А13:J22, так как при расчетах будем использовать исходные значения монет в каждой
                        клетке. В ячейку А13 напишем значение =A1. Для каждой ячейки левого столбца это будет сумма всех ячеек выше от текущей. Внесем в ячейку А14
                        формулу =A2+A13 и скопируем за маркер вниз до ячейки A22. Далее в ячейку B13 вставим формулу =B1+МАКС(A13;B12) и скопируем за маркер в ячейки
                        B13:J22. Значение в ячейке J22 будет максимальной денежной суммой, которую сможет собрать Робот, — 1212.<br>
                        Аналогичным образом найдём значение минимальной денежной суммы. Вместо функции МАКС в диапазоне ячеек B13:J22 напишем функцию МИН. В таком
                        случае значение в ячейке J22 будет минимальной денежной суммой, которую сможет собрать Робот, — 392.<br>
                        <b>Ответ: 1212392.</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>
                             Квадрат разлинован на N×N клеток (1 < N < 17). Исполнитель Робот может перемещаться по клеткам, выполняя за одно перемещение одну
                             из двух команд: вправо или вниз. По команде вправо Робот перемещается в соседнюю правую клетку, по команде вниз — в соседнюю нижнюю.
                             При попытке выхода за границу квадрата Робот разрушается. Перед каждым запуском Робота в каждой клетке квадрата лежит монета достоинством
                             от 1 до 100. Посетив клетку, Робот забирает монету с собой; это также относится к начальной и конечной клетке маршрута Робота.
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie18/zadanie18_3.xlsx" style="text-align:center; display:block;" download>Загрузить</a>
                            Откройте файл. Определите максимальную и минимальную денежную сумму, которую может собрать Робот, пройдя из левой верхней клетки в правую
                            нижнюю. В ответ запишите два числа друг за другом без разделительных знаков — сначала максимальную сумму, затем минимальную.<br>
                            Исходные данные представляют собой электронную таблицу размером N×N, каждая ячейка которой соответствует клетке квадрата.<br>
                            <i>Пример входных данных:</i>
                            <img src="{{ url_for('static', filename='zad1_18.png') }}" alt="Схема дорог" style="max-width: 450px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                            Для указанных входных данных ответом должна быть пара чисел 41 и 22.

                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Для поиска максимального значения будем работать с областью А13:J22, так как при расчетах будем использовать исходные значения монет
                            в каждой клетке. В ячейку А13 напишем значение =A1. Для каждой ячейки левого столбца это будет сумма всех ячеек выше от текущей. Внесем
                            в ячейку А14 формулу =A2+A13 и скопируем за маркер вниз до ячейки A22. Далее в ячейку B13 вставим формулу =B1+МАКС(A13;B12) и скопируем
                            за маркер в ячейки B13:J22. Значение в ячейке J22 будет максимальной денежной суммой, которую сможет собрать Робот, — 1372.<br>
                            Аналогичным образом найдём значение минимальной денежной суммы. Вместо функции МАКС в диапазоне ячеек B13:J22 напишем функцию МИН. В
                            таком случае значение в ячейке J22 будет минимальной денежной суммой, которую сможет собрать Робот, — 648.
                            <br><b>Ответ: 1372648.</b></p>
                   </div>

                   <div class="attraction" id="zad5">
                       <h2>Задача 5</h2>
                       <p>
                            Квадрат разлинован на N×N клеток (1 < N < 17). Исполнитель Робот может перемещаться по клеткам, выполняя за одно перемещение одну из двух
                            команд: вправо или вверх. По команде вправо Робот перемещается в соседнюю правую клетку, по команде вверх — в соседнюю верхнюю. При попытке
                            выхода за границу квадрата Робот разрушается. Перед каждым запуском Робота в каждой клетке квадрата лежит монета достоинством от 1 до 100.
                            Посетив клетку, Робот забирает монету с собой; это также относится к начальной и конечной клетке маршрута Робота.
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie18/zadanie18_4.xlsx" style="text-align:center; display:block;" download>Загрузить</a>
                            Откройте файл. Определите максимальную и минимальную денежную сумму, которую может собрать Робот, пройдя из левой нижней клетки в правую
                            верхнюю. В ответ запишите два числа друг за другом без разделительных знаков — сначала максимальную сумму, затем минимальную.<br>
                            Исходные данные представляют собой электронную таблицу размером N×N, каждая ячейка которой соответствует клетке квадрата.<br>
                            <i>Пример входных данных:</i>
                            <img src="{{ url_for('static', filename='zad1_18.png') }}" alt="Схема дорог" style="max-width: 450px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                            Для указанных входных данных ответом должна быть пара чисел 35 и 15.
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Для поиска максимального значения будем работать с областью А13:J22, так как при расчетах будем использовать исходные значения монет в
                            каждой клетке. В ячейку А22 напишем значение =A10. Для каждой ячейки левого столбца это будет сумма всех ячеек ниже от текущей. Внесем в
                            ячейку А21 формулу =A9+A22 и скопируем за маркер вверх до ячейки A13. Далее в ячейку B22 вставим формулу =B10+МАКС(A22;B23) и скопируем
                            за маркер в ячейки B13:J22. Значение в ячейке J13 будет максимальной денежной суммой, которую сможет собрать Робот, — 1270.<br>
                            Аналогичным образом найдём значение минимальной денежной суммы. Вместо функции МАКС в диапазоне ячеек B13:J22 напишем функцию МИН.
                            В таком случае значение в ячейке J13 будет минимальной денежной суммой, которую сможет собрать Робот, — 611.
                            <br><b>Ответ: 1270611.</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_25')
def zad_25():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 25">
               <title>ЕГЭ. Задание № 25</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 25</h1>
                   <p>Обработка целочисленной информации</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>
                            Назовём маской числа последовательность цифр, в которой также могут встречаться следующие символы:<br>
                            — символ «?» означает ровно одну произвольную цифру;<br>
                            — символ «*» означает любую последовательность цифр произвольной длины; в том числе «*» может задавать и пустую последовательность.<br>
                            <i>Например</i>, маске 123*4?5 соответствуют числа 123405 и 12300405.<br>
                            Среди натуральных чисел, не превышающих 109, найдите все числа, соответствующие маске 12345?7?8, делящиеся на число 23 без остатка.<br>
                            В ответе запишите в первом столбце таблицы все найденные числа в порядке возрастания, а во втором столбце — соответствующие им результаты деления этих чисел на 23.<br>
                            Количество строк в таблице для ответа избыточно.

                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        for i in range(123450708,123460000):<br>
                        &emsp;if (i%23==0) and (i%10==8) and ((i//100)%10==7):<br>
                            &emsp;&emsp;print(i, i//23)
                        <br><b>Ответ:<br> 123450798 5367426<br>
                                    123451718 5367466<br>
                                    123453788 5367556<br>
                                    123454708 5367596<br>
                                    123456778 5367686<br>
                                    123459768 5367816</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>
                            Назовём маской числа последовательность цифр, в которой также могут встречаться следующие символы:<br>
                            — символ «?» означает ровно одну произвольную цифру;<br>
                            — символ «*» означает любую последовательность цифр произвольной длины; в том числе «*» может задавать и пустую последовательность.<br>
                            <i>Например</i>, маске 123*4?5 соответствуют числа 123405 и 12300405.<br>
                            Среди натуральных чисел, не превышающих 1010, найдите все числа, соответствующие маске 1?2139*4, делящиеся на 2023 без остатка.
                            В ответе запишите в первом столбце таблицы все найденные числа в порядке возрастания, а во втором столбце — соответствующие им результаты деления этих чисел на 2023.<br>
                            Количество строк в таблице для ответа избыточно.

                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            for i in range(2023,10**10, 2023):<br>
                            &emsp;if (i%10==4) and (str(i)[2:6] == '2139') and (str(i)[0] == '1'):<br>
                                &emsp;&emsp;print(i, i//2023)
                            <br> <b>Ответ:<br> 162139404 80148<br>
                                                1321399324 653188<br>
                                                1421396214 702618<br>
                                                1521393104 752048</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>
                            Маска числа — это последовательность цифр, в которой могут встречаться специальные символы «?» и «*». Символ «?» означает
                            ровно одну произвольную цифру, символ «*» означает произвольную (в том числе пустую) последовательность цифр.<br>
                            <i>Пример.</i> Маске 123*4?5 соответствуют числа 123405 и 12376415.<br>
                            Найдите все натуральные числа, не превышающие 1010, которые соответствуют маске 1?6961*5 и при этом без остатка делятся на 3013.<br>
                            В ответе запишите все найденные числа в порядке возрастания.

                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        for i in range(0, 10**10, 3013):<br>
                            &emsp;s = str(i)<br>
                            &emsp;if s[0] == '1' and s[2:6] == '6961' and s[-1] == '5':<br>
                                &emsp;&emsp;print(s)<br>
                        <b>Ответ:<br>1069615<br>
                                    1769610225<br>
                                    1869611695<br>
                                    1969613165</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>
                             Назовём маской числа последовательность цифр, в которой также могут встречаться следующие символы:<br>
                            — символ «?» означает ровно одну произвольную цифру;<br>
                            — символ «*» означает любую последовательность — цифр произвольной длины; в том числе «*» может задавать и пустую последовательность.<br>
                            Например, маске 123*4?5 соответствуют числа 123405 и 12300405.<br>
                            Среди натуральных чисел, не превышающих 108, найдите все числа, соответствующие маске 3?1*57, делящиеся на 2023 без остатка.<br>
                            В ответе запишите в первом столбце таблицы все найденные числа в порядке возрастания, а во втором столбце — соответствующие им результаты деления этих чисел на 2023.<br>
                            Количество строк в таблице для ответа избыточно.

                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            from fnmatch import *<br>
                            for x in range(0, 10**8, 2023): <br>
                            &emsp;if fnmatch(str(x), '3?1*57'):<br>
                            &emsp;&emsp;print(x, x // 2023)
                            <br><b>Ответ:<br> 321657 159<br>
                                    34105757 16859<br>
                                    35117257 17359<br>
                                    36128757 17859<br>
                                    37140257 18359<br>
                                    38151757 18859<br>
                                    39163257 19359</b></p>
                   </div>

                   <div class="attraction" id="zad5">
                       <h2>Задача 5</h2>
                       <p>
                            Маска числа — это последовательность цифр, в которой могут встречаться специальные символы «?» и «*». Символ «?» означает ровно
                            одну произвольную цифру, символ «*» означает произвольную (в том числе пустую) последовательность цифр.<br>
                            <i>Например</i>, маске 123*4?5 соответствуют числа 123405 и 12376415.<br>
                            Найдите все натуральные числа, не превышающие 1010, которые соответствуют маске 1*4239?7 и при этом без остатка делятся на 3147.<br>
                            В ответе запишите все найденные числа в порядке возрастания.
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            from fnmatch import *<br>
                            for x in range(0, 10**10, 3147): <br>
                            &emsp;if fnmatch(str(x), '1*4239?7'):<br>
                            &emsp;&emsp;print(x)
                            <br><b>Ответ:<br> 100423917<br>
                                            176423967<br>
                                            1374423927<br>
                                            1450423977<br>
                                            1973423907</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_26')
def zad_26():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 26">
               <title>ЕГЭ. Задание № 26</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 26</h1>
                   <p>Обработка целочисленной информации</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>
                            Системный администратор раз в неделю создаёт архив пользовательских файлов. Однако объём диска, куда он помещает архив, может быть меньше,
                            чем суммарный объём архивируемых файлов. Известно, какой объём занимает файл каждого пользователя.<br>
                            По заданной информации об объёме файлов пользователей и свободном объёме на архивном диске определите максимальное
                            число пользователей, чьи файлы можно сохранить в архиве, а также максимальный размер имеющегося файла, который может
                            быть сохранён в архиве, при условии, что сохранены файлы максимально возможного числа пользователей.<br>
                            <b>Входные данные.</b>
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie26/26_demo.txt" style="text-align:center; display:block;" download>Загрузить</a>
                            В первой строке входного файла находятся два числа: S — размер свободного места на диске (натуральное число, не превышающее 10000)
                            и N — количество пользователей (натуральное число, не превышающее 1000). В следующих N строках находятся значения объёмов файлов каждого
                            пользователя (все числа натуральные, не превышающие 100), каждое в отдельной строке.<br>
                            Запишите в ответе два числа: сначала наибольшее число пользователей, чьи файлы могут быть помещены в архив, затем максимальный
                            размер имеющегося файла, который может быть сохранён в архиве, при условии, что сохранены файлы максимально возможного числа пользователей.<br>
                            <b>Пример входного файла:</b><br>
                            100 4<br>
                            80<br>
                            30<br>
                            50<br>
                            40<br>
                            При таких исходных данных можно сохранить файлы максимум двух пользователей. Возможные объёмы этих двух файлов — 30 и 40, 30 и 50 или 40 и 50.
                            Наибольший объём файла из перечисленных пар — 50, поэтому ответ для приведённого примера:<br>
                            2 50
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        f = open('26_demo.txt')<br>
                        data = f.readlines()<br>
                        s = data[0].split()<br>
                        s = int(s[0])<br>
                        del (data[0]) <br>
                        for i in range(0, len(data)):<br>
                            &emsp;data[i] = int(data[i])<br>
                        data = sorted(data)<br>
                        summa = 0<br>
                        for count in range(0, len(data)):<br>
                            &emsp;if summa + data[count] > s: break<br>
                            &emsp;summa += data[count]<br>
                        print(count)<br>
                        zapas = s - summa<br>
                        for i in range(0, len(data)):<br>
                            &emsp;if data[i] - data[count - 1] <= zapas:<br>
                                &emsp;&emsp;itog = data[i]<br>
                        print(itog)

                        <br><b>Ответ: 568 50.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>
                            Системный администратор раз в неделю создаёт архив пользовательских файлов. Однако объём диска, куда он помещает архив, может
                            быть меньше, чем суммарный объём архивируемых файлов. Известно, какой объём занимает файл каждого пользователя.<br>
                            По заданной информации об объёме файлов пользователей и свободном объёме на архивном диске определите максимальное число
                            пользователей, чьи файлы можно сохранить в архиве, а также максимальный размер имеющегося файла, который может быть сохранён
                            в архиве, при условии, что сохранены файлы максимально возможного числа пользователей.<br>
                            <b>Входные данные.</b><br>
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=71189" style="text-align:center; display:block;" download>Загрузить</a>
                            В первой строке входного файла находятся два числа: S — размер свободного места на диске (натуральное число, не превышающее 10000)
                            и N — количество пользователей (натуральное число, не превышающее 4000). В следующих N строках находятся значения объёмов файлов
                            каждого пользователя (все числа натуральные, не превышающие 100), каждое в отдельной строке.<br>
                            Запишите в ответе два числа: сначала наибольшее число пользователей, чьи файлы могут быть помещены в архив, затем
                            максимальный размер имеющегося файла, который может быть сохранён в архиве, при условии, что сохранены
                            файлы максимально возможного числа пользователей.<br>
                            <b>Пример входного файла:</b><br>
                            100 4<br>
                            80<br>
                            30<br>
                            50<br>
                            40<br>
                            При таких исходных данных можно сохранить файлы максимум двух пользователей. Возможные объёмы этих двух файлов —
                            30 и 40, 30 и 50 или 40 и 50. Наибольший объём файла из перечисленных пар — 50, поэтому ответ для приведённого примера:<br>
                            2 50
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            f = open('27880.txt')<br>
                            s = int(f.readline().split()[0])<br>
                            a = [int(i) for i in f]<br>
                            a.sort()<br>
                            s1 = 0<br>
                            for i in range(0,len(a)):<br>
                                &emsp;if s1 + a[i] > s: break<br>
                                &emsp;s1 += a[i]<br>
                                &emsp;i1 = i<br>
                            s2 = s1 - a[i1]<br>
                            for j in range(i1, len(a)):<br>
                                &emsp;if s2 + a[j] > s: break<br>
                                &emsp;p = a[j]<br>
                            print(i1 + 1,p)
                            <br> <b>Ответ: 611 27.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>
                            Системный администратор раз в неделю создаёт архив пользовательских файлов. Однако объём диска, куда он помещает архив, может быть меньше,
                            чем суммарный объём архивируемых файлов. Известно, какой объём занимает файл каждого пользователя.<br>
                            По заданной информации об объёме файлов пользователей и свободном объёме на архивном диске определите максимальное число
                            пользователей, чьи файлы можно сохранить в архиве, а также максимальный размер имеющегося файла, который может быть сохранён в
                            архиве, при условии, что сохранены файлы максимально возможного числа пользователей.<br>
                            <b>Входные данные.</b><br>
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=71193" style="text-align:center; display:block;" download>Загрузить</a>
                            В первой строке входного файла находятся два числа: S — размер свободного места на диске (натуральное число, не превышающее 10000)
                            и N — количество пользователей (натуральное число, не превышающее 4000). В следующих N строках находятся значения объёмов файлов
                            каждого пользователя (все числа натуральные, не превышающие 100), каждое в отдельной строке.<br>
                            Запишите в ответе два числа: сначала наибольшее число пользователей, чьи файлы могут быть
                            помещены в архив, затем максимальный размер имеющегося файла, который может быть сохранён в
                            архиве, при условии, что сохранены файлы максимально возможного числа пользователей.<br>
                            <b>Пример входного файла:</b><br>
                            100 4<br>
                            80<br>
                            30<br>
                            50<br>
                            40<br>
                            При таких исходных данных можно сохранить файлы максимум двух пользователей. Возможные объёмы этих двух файлов — 30 и 40, 30 и 50 или 40 и 50.
                            Наибольший объём файла из перечисленных пар — 50, поэтому ответ для приведённого примера:<br>
                            2 50
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        f = open('27884.txt')<br>
                        data = f.readlines()<br>
                        s = data[0].split()<br>
                        s = int(s[0])<br>
                        del (data[0])  # первая строка больше не нужна, удаляем ее<br>
                        for i in range(0, len(data)):<br>
                            &emsp;data[i] = int(data[i])<br>
                        data = sorted(data)<br>
                        summa = 0<br>
                        for count in range(0, len(data)):<br>
                            &emsp;if summa + data[count] > s: break<br>
                            &emsp;summa += data[count]<br>
                        print(count)<br>
                        zapas = s - summa<br>
                        for i in range(0, len(data)):<br>
                            &emsp;if data[i] - data[count - 1] <= zapas:<br>
                                &emsp;&emsp;itog = data[i]<br>
                        print(itog)<br>
                        <b>Ответ: 813 35.</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>
                            Системный администратор раз в неделю создаёт архив пользовательских файлов. Однако объём диска, куда он помещает архив,
                            может быть меньше, чем суммарный объём архивируемых файлов. Известно, какой объём занимает файл каждого пользователя.<br>
                            По заданной информации об объёме файлов пользователей и свободном объёме на архивном диске определите максимальное число пользователей,
                            чьи файлы можно сохранить в архиве, а также максимальный размер имеющегося файла, который может быть сохранён в архиве, при
                            условии, что сохранены файлы максимально возможного числа пользователей.<br>
                            <b>Входные данные.</b><br>
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=71196" style="text-align:center; display:block;" download>Загрузить</a>
                            В первой строке входного файла находятся два числа: S — размер свободного места на диске (натуральное число, не превышающее 10000)
                            и N — количество пользователей (натуральное число, не превышающее 2000). В следующих N строках находятся значения объёмов
                            файлов каждого пользователя (все числа натуральные, не превышающие 100), каждое в отдельной строке.<br>
                            Запишите в ответе два числа: сначала наибольшее число пользователей, чьи файлы могут быть помещены в
                            архив, затем максимальный размер имеющегося файла, который может быть сохранён в архиве, при условии,
                            что сохранены файлы максимально возможного числа пользователей.<br>
                            Пример входного файла:<br>
                            100 4<br>
                            80<br>
                            30<br>
                            50<br>
                            40<br>
                            При таких исходных данных можно сохранить файлы максимум двух пользователей. Возможные объёмы этих
                            двух файлов — 30 и 40, 30 и 50 или 40 и 50. Наибольший объём файла из перечисленных пар — 50, поэтому ответ для приведённого примера:<br>
                            2 50
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            f = open('27887.txt') <br>
                            data = f.readlines()<br>
                            s = data[0].split()<br>
                            s = int(s[0])<br>
                            del (data[0])  <br>
                            for i in range(0, len(data)):<br>
                                &emsp;data[i] = int(data[i])<br>
                            data = sorted(data)<br>
                            summa = 0<br>
                            for count in range(0, len(data)):<br>
                                &emsp;if summa + data[count] > s: break<br>
                                &emsp;summa += data[count]<br>
                            print(count)<br>
                            zapas = s - summa<br>
                            for i in range(0, len(data)):<br>
                                &emsp;if data[i] - data[count - 1] <= zapas:<br>
                                    &emsp;&emsp;itog = data[i]<br>
                            print(itog)
                            <br><b>Ответ: 459 45.</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_27')
def zad_27():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 27">
               <title>ЕГЭ. Задание № 27</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 27</h1>
                   <p>Программирование</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>
                            Имеется набор данных, состоящий из пар положительных целых чисел. Необходимо выбрать из каждой пары ровно одно число так,
                            чтобы сумма всех выбранных чисел не делилась на 5 и при этом была максимально возможной. Гарантируется, что искомую сумму получить можно.
                            Программа должна напечатать одно число — максимально возможную сумму, соответствующую условиям задачи.<br>
                            <b>Входные данные.</b>
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie27/27-A_1.txt" style="text-align:center; display:block;" download>Файл A</a>
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie27/27-B_1.txt" style="text-align:center; display:block;" download>Файл B</a>
                            Даны два входных файла (файл A и файл B), каждый из которых содержит в первой строке количество пар N (1 ≤ N ≤ 100000). Каждая из
                            следующих N строк содержит два натуральных числа, не превышающих 10000.<br>
                            Пример организации исходных данных во входном файле:<br>
                            6<br>
                            1 3<br>
                            5 12<br>
                            6 9<br>
                            5 4<br>
                            3 3<br>
                            1 1<br>
                            Для указанных входных данных значением искомой суммы должно быть число 33.<br>
                            В ответе укажите два числа: сначала значение искомой суммы для файла А, затем для файла B.
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        f = open('27-B_1.txt')<br>
                        n = int(f.readline())<br>
                        s, minn = 0, 20001<br>
                        for i in range(n):<br>
                            &emsp;x, y = map(int, f.readline().split())<br>
                            &emsp;s += max(x, y)<br>
                            &emsp;d = abs(x - y)<br>
                            &emsp;if d % 5 != 0 :<br>
                                &emsp;&emsp;minn = min(d, minn)<br>
                        if s % 5 != 0:<br>
                            &emsp;print(s)<br>
                        else:<br>
                            &emsp;print(s - minn)<br>
                        <br><b>Ответ: A — 118951, B — 394491666.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>
                            Дана последовательность N целых положительных чисел. Рассматриваются все пары элементов последовательности, разность которых чётна,
                            и в этих парах, по крайней мере, одно из чисел пары делится на 17. Порядок элементов в паре неважен. Среди всех таких пар нужно найти
                            и вывести пару с максимальной суммой элементов. Если одинаковую максимальную сумму имеет несколько пар, можно вывести любую из них.
                            Если подходящих пар в последовательности нет, нужно вывести два нуля.<br>
                            <b>Входные данные.</b>
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie27/27991_A.txt" style="text-align:center; display:block;" download>Файл A</a>
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie27/27991_B.txt" style="text-align:center; display:block;" download>Файл B</a>
                            В первой строке входных данных задаётся количество чисел N (2 ≤ N ≤ 10000). В каждой из последующих N строк записано одно натуральное
                            число, не превышающее 10000.<br>
                            Пример организации исходных данных во входном файле:<br>
                            5<br>
                            34<br>
                            12<br>
                            51<br>
                            52<br>
                            51<br>
                            <i>Пример выходных данных для приведённого выше примера входных данных:</i><br>
                            51 51 В ответе укажите четыре числа: сначала значение искомой пары для файла А (два числа через пробел), затем для файла B (два числа через пробел).
                            Числа пар впишите в порядке убывания.
                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            f = open('27991_A.txt')<br>
                            n = int(f.readline())<br>
                            nums = [0]*4 # максимальное число в каждой из категорий (см. ниже)<br>
                            pair = [0,0] # наилучшая пара<br>
                            for s in f:<br>
                                &emsp;x=int(s)<br>
                                &emsp;ctg = (x%17!=0)*2 + x % 2 # ctg - категория (0-3):<br>
                                &emsp;# 0 - четное, делится на 17; 2 - четное, не делится на 17;<br>
                                &emsp;# 1 - нечетное, делится на 17; 3 - нечетное, не делится на 17;<br>
                                &emsp;second = max(nums[ctg],nums[ctg+2]) if ctg < 2 else nums[ctg-2]<br>
                                &emsp;if second > 0 and x + second > sum(pair):<br>
                                    &emsp;&emsp;pair = sorted([x,second],reverse=True)<br>
                                &emsp;nums[ctg] = max(nums[ctg],x)<br>
                            print(*pair)
                            <br> <b>Ответ: A — 8759 3077, B — 10000 9996.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>
                            Имеется набор данных, состоящий из пар положительных целых чисел. Необходимо выбрать из каждой пары ровно одно число так,
                            чтобы сумма всех выбранных чисел не делилась на 3 и при этом была максимально возможной. Гарантируется, что искомую сумму
                            получить можно. Программа должна напечатать одно число — максимально возможную сумму, соответствующую условиям задачи.<br>
                            <b>Входные данные.</b>
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie27/27-A_demo.txt" style="text-align:center; display:block;" download>Файл A</a>
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie27/27-B_demo.txt" style="text-align:center; display:block;" download>Файл B</a>
                            Даны два входных файла (файл A и файл B), каждый из которых содержит в первой строке количество пар N (1 ≤ N ≤ 100000).
                            Каждая из следующих N строк содержит два натуральных числа, не превышающих 10000.<br>
                            <i>Пример организации исходных данных во входном файле:</i><br>
                            6<br>
                            1 3<br>
                            5 12<br>
                            6 9<br>
                            5 4<br>
                            3 3<br>
                            1 1<br>
                            Для указанных входных данных значением искомой суммы должно быть число 32.<br>
                            В ответе укажите два числа: сначала значение искомой суммы для файла А, затем для файла B.

                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        f = open("27-B_demo (2).txt")  # для файла A замените название<br>
                        s = f.readlines()<br>
                        n = int(s[0])  # количество пар<br>
                        summi = 0<br>
                        d = 10**6<br>
                        for i in range(1, n + 1):<br>
                            &emsp;x, y = map(int, s[i].split())<br>
                            &emsp;summi += max(x, y)<br>
                            &emsp;if abs(x - y) % 3 != 0:<br>
                                &emsp;&emsp;d = min(d, abs(x - y))<br>
                        if summi % 3 != 0:<br>
                            &emsp;print(summi)<br>
                        else:<br>
                            &emsp;print(summi - d)<br>
                        <b>Ответ: A — 127127, B — 399762080.</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>
                            На вход программы поступает последовательность из N целых положительных чисел. Рассматриваются все пары различных элементов последовательности
                            (элементы пары не обязаны стоять в последовательности рядом), такие, что ai > aj при i < j ≤ N. Среди пар, удовлетворяющих этому условию,
                            необходимо найти и вывести пару с максимальной суммой элементов, которая делится на 120. Если среди найденных пар максимальную сумму имеют
                            несколько, то можно напечатать любую из них. Если пар заданным условием нет, то программа должна вывести 00.<br>
                            <b>Входные данные.</b><br>
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie27/28133_A.txt" style="text-align:center; display:block;" download>Файл A</a>
                            <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie27/28133_B.txt" style="text-align:center; display:block;" download>Файл B</a>
                            В первой строке входных данных задаётся количество чисел N (1 ≤ N ≤ 1000). В каждой из последующих N строк
                            записано одно натуральное число, не превышающее 10000.<br>
                            В качестве результата программа должна напечатать элементы искомой пары. Если таких пар несколько, можно вывести любую из них.<br>
                            <i>Пример организации исходных данных во входном файле:</i><br>
                            7<br>
                            1<br>
                            119<br>
                            2<br>
                            118<br>
                            3<br>
                            237<br>
                            123<br>
                            <i>Пример выходных данных для приведённого выше примера входных данных:</i><br>
                            237 123 В ответе укажите четыре числа: сначала значение искомой суммы для файла А (два числа через пробел), затем для файла B (два числа через пробел).
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            f = open('28133_B.txt')<br>
                            n=int(f.readline())<br>
                            a = [int(i.strip()) for i in f]<br>
                            x = 0<br>
                            y = 0<br>
                            max_xy = 0<br>
                            for i in range (len(a)-1):<br>
                                &emsp;for k in range(i+1,len(a)):<br>
                                    &emsp;&emsp;if(a[i]+a[k])%120==0 and max_xy < a[i]+a[k] and a[i] > a[k]:<br>
                                        &emsp;&emsp;&emsp;x =a[i]<br>
                                        &emsp;&emsp;&emsp;y = a[k]<br>
                                        &emsp;&emsp;&emsp;max_xy=a[i]+a[k]<br>
                            print(x,y)
                            <br><b>Ответ: A — 00, B — 9991 9689 или 9971 9709.</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


@app.route('/zad_3')
def zad_3():
    html_content = '''
           <!DOCTYPE html>
           <html lang="ru">
           <head>
               <meta charset="UTF-8">
               <meta name="viewport" content="width=device-width, initial-scale=1.0">
               <meta name="description" content="ЕГЭ. Задание № 3">
               <title>ЕГЭ. Задание № 3</title>
               <link rel="stylesheet" href="2.css">

               <style>
               body {
                   font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                   margin: 0;
                   padding: 0;
                   color: #444;
                   background: #f4f4f9;
                   line-height: 1.6;
               }


               header {
                   background: linear-gradient(135deg, #3b5998, #3b5998);
                   color: #fff;
                   text-align: center;
                   padding: 2rem 0;
                   box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
               }

               header h1 {
                   margin: 0;
                   font-size: 2.5rem;
                   letter-spacing: 1px;
               }


               header p {
                   font-size: 1.2rem;
                   margin-top: 0.5rem;
               }

               nav {
                   text-align: center;
                   padding: 0.7rem 0;
                   position: sticky;
                   top: 0;
                   z-index: 1000;
               }

               nav a {
                   color: #000000;
                   text-decoration: none;
                   margin: 0 1rem;
                   font-size: 1.1rem;
                   transition: color 0.3s ease;
               }

               nav a:hover {
                   color: #DAA520;
               }

               .container {
                   max-width: 750px;
                   margin: 2rem auto;
                   padding: 0 1rem;

               }

               .attraction {
                   background: #fff;
                   border-radius: 8px;
                   margin-bottom: 2rem;
                   overflow: hidden;
                   box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                   transition: transform 0.3s ease, box-shadow 0.3s ease;
               }

               .attraction:hover {
                   transform: scale(1.03);
                   box-shadow: 0 8px 16px rgba(0, 0, 0, 0.2);
               }



               .attraction h2 {
                   margin: 1rem 0 0.5rem;
                   font-size: 1.8rem;
                   color: #333;
                   text-align: center;
               }

               .attraction p {
                   margin: 0 1.5rem 1.5rem;
                   font-size: 0.9rem;
                   text-align: justify;
               }
               #outer
               {
                   width:100%;
                   text-align: center;
               }

               .text-for-jobtype {
                 display: none;
               }

               #jt-webapp:checked~#t-webapp {
                 display: block;
               }


           </style>
           </head>
           <body>
               <header>
                   <h1>Задание № 3</h1>
                   <p>Поиск информации в реляционных базах данных</p>
               </header>

               <div class="container">
                   <div class="attraction" id="zad1">
                       <h2>Задача 1</h2>
                       <p>
                           В файле приведён фрагмент базы данных «Продукты» о поставках товаров в магазины районов города. База данных состоит из трёх таблиц.
                           <a href="https://inf-ege.sdamgia.ru/get_file?id=91368" style="text-align:center; display:block;" download>Загрузить</a>
                           Таблица «Движение товаров» содержит записи о поставках товаров в магазины в течение первой декады июня 2021 г., а также информацию о проданных
                           товарах. Поле Тип операции содержит значение Поступление или Продажа, а в соответствующее поле Количество упаковок, шт. занесена информация о
                           том, сколько упаковок товара поступило в магазин или было продано в течение дня. Заголовок таблицы имеет следующий вид.
                           <img src="{{ url_for('static', filename='zad1_3.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                           Используя информацию из приведённой базы данных, определите, на сколько увеличилось количество упаковок яиц диетических, имеющихся в
                           наличии в магазинах Заречного района за период с 1 по 10 июня.<br>
                            В ответе запишите только число.

                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        Открыв файл, перейдём на лист «Магазин». Воспользуемся стандартными средствами редактора Microsoft Excel, требуется отфильтровать записи в
                        таблице, оставив только записи для магазинов Заречного района. Для этого включим фильтр.<br>
                        Перейдём на лист «Товар». В этой таблице, воспользовавшись средствами поиска, найдём строку с товаром «Яйцо диетическое». Артикул товара — 15.<br>
                        Теперь перейдём на лист «Движение товаров». Снова воспользуемся фильтром по столбцу «ID магазина», чтобы вывести в таблице только те записи,
                        которые относятся к магазинам Заречного района. В фильтре отметим те ID магазинов, которые были найдены в таблице «Магазин», — M3, M9, M11 и M14.
                        Также применим фильтр к столбцу «Артикул», чтобы оставить только записи о движении товаров по артикулу 15.<br>
                        Далее необходимо посчитать количество упаковок яиц диетических, имеющихся в наличии в магазинах Заречного района. Заметим, что все движения
                        попадают в период с 1 по 10 июня включительно. Скопируем полученную таблицу на отдельный лист и отсортируем записи по столбцу «Тип операции».<br>
                        Окончательно, воспользовавшись формулой <b>=СУММ(E2:E9)-СУММ(E10:E17)</b>, получаем ответ — 966.
                        <br><b>Ответ: 966.</b></p>

                   </div>
                   <div class="attraction" id="zad2">
                       <h2>Задача 2</h2>
                       <p>
                            В файле приведён фрагмент базы данных «Продукты» о поставках товаров в магазины районов города. База данных состоит из трёх таблиц.
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=91533" style="text-align:center; display:block;" download>Загрузить</a>
                            Таблица «Движение товаров» содержит записи о поставках товаров в магазины в течение первой декады июня 2021 г., а также информацию о
                            проданных товарах. Поле Тип операции содержит значение Поступление или Продажа, а в соответствующее поле Количество упаковок, шт.
                            занесена информация о том, сколько упаковок товара поступило в магазин или было продано в течение дня. Заголовок таблицы имеет
                            следующий вид.
                            <img src="{{ url_for('static', filename='zad2_3.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                            Используя информацию из приведённой базы данных, определите, на сколько увеличилось количество упаковок крупы манной, имеющихся в наличии в магазинах
                            Первомайского района, за период с 1 по 10 июня включительно.<br>
                            В ответе запишите только число.

                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Открыв файл, перейдём на лист «Магазин». Воспользуемся стандартными средствами редактора Microsoft Excel, требуется отфильтровать
                            записи в таблице, оставив только записи для магазинов Первомайского района. Для этого включим фильтр.<br>
                            Перейдём на лист «Товар». В этой таблице, воспользовавшись средствами поиска, найдём строку с товаром «Крупа манная». Артикул товара — 18.<br>
                            Теперь перейдём на лист «Движение товаров». Снова воспользуемся фильтром по столбцу «ID магазина», чтобы вывести в таблице только те
                            записи, которые относятся к магазинам Первомайского района. В фильтре отметим те ID магазинов, которые были найдены в таблице «Магазин»,
                            — M2, M4, M7, М8, М12, М13 и M16. Также применим фильтр к столбцу «Артикул», чтобы оставить только записи о движении товаров по артикулу 18.<br>
                            Далее необходимо посчитать количество упаковок крупы манной, имеющихся в наличии в магазинах Первомайского района. Заметим, что все движения
                            попадают в период с 1 по 10 июня включительно. Скопируем полученную таблицу на отдельный лист и отсортируем записи по столбцу «Тип операции».<br>
                            Окончательно, воспользовавшись формулой <b>=СУММ(E2:E8)-СУММ(E9:E15)</b>, получаем ответ — 820.
                            <br> <b>Ответ: 820.</b></p>

                   </div>
                   <div class="attraction" id="zad3">
                       <h2>Задача 3</h2>
                       <p>
                            В файле приведён фрагмент базы данных «Продукты» о поставках товаров в магазины районов города. База данных состоит из трёх таблиц.<br>
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=91573" style="text-align:center; display:block;" download>Загрузить</a>
                            Таблица «Движение товаров» содержит записи о поставках товаров в магазины в течение первой декады июня 2021 г., а также информацию о
                            проданных товарах. Поле Тип операции содержит значение Поступление или Продажа, а в соответствующее поле Количество упаковок, шт.
                            занесена информация о том, сколько упаковок товара поступило в магазин или было продано в течение дня. Заголовок таблицы имеет следующий вид.
                            <img src="{{ url_for('static', filename='zad2_3.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                            Используя информацию из приведённой базы данных, определите, сколько килограммов паштета из куриной печени было продано в магазинах Заречного
                            района за период с 1 по 10 июня включительно.<br>
                            В ответе запишите только число.

                       </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                        Открыв файл, перейдём на лист «Магазин». Воспользуемся стандартными средствами редактора Microsoft Excel, требуется отфильтровать
                        записи в таблице, оставив только записи для магазинов Заречного района. Для этого включим фильтр.<br>
                        Перейдём на лист «Товар». В этой таблице, воспользовавшись средствами поиска, найдём строку с товаром «Паштет из куриной печени». Артикул товара — 63.<br>
                        Теперь перейдём на лист «Движение товаров». Снова воспользуемся фильтром по столбцу «ID магазина», чтобы вывести в таблице только те записи,
                        которые относятся к магазинам Заречного района. В фильтре отметим те ID магазинов, которые были найдены в таблице «Магазин», — M3, M9, M11 и M14.
                        Также применим фильтр к столбцам «Артикул» и «Тип операции», чтобы оставить только записи о продаже товаров по артикулу 63.<br>
                        Далее необходимо посчитать количество упаковок паштета из куриной печени, проданных в магазинах Заречного района. Заметим, что все движения
                        попадают в период с 1 по 10 июня включительно. Скопируем полученную таблицу на отдельный лист.<br>
                        Окончательно, воспользовавшись формулой <b>=СУММ(E2:E5)*0,2</b>, получим ответ — 24.<br>
                        <b>Ответ: 24.</b></p>

                   </div>

                    <div class="attraction" id="zad4">
                       <h2>Задача 4</h2>
                       <p>
                            В файле приведён фрагмент базы данных «Продукты» о поставках товаров в магазины районов города. База данных состоит из трёх таблиц.<br>
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=91579" style="text-align:center; display:block;" download>Загрузить</a>
                            Таблица «Движение товаров» содержит записи о поставках товаров в магазины в течение первой декады июня 2021 г., а также информацию
                            о проданных товарах. Поле Тип операции содержит значение Поступление или Продажа, а в соответствующее поле Количество упаковок, шт.
                            занесена информация о том, сколько упаковок товара поступило в магазин или было продано в течение дня. Заголовок таблицы имеет следующий вид.<br>
                            <img src="{{ url_for('static', filename='zad2_3.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                            Используя информацию из приведённой базы данных, определите, сколько килограмм творожка детского сладкого было продано в магазинах
                            Заречного района за период с 1 по 10 июня включительно.<br>
                            В ответе запишите только число.
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Открыв файл, перейдём на лист «Магазин». Воспользуемся стандартными средствами редактора Microsoft Excel, требуется отфильтровать записи
                            в таблице, оставив только записи для магазинов Заречного района.<br>
                            Перейдём на лист «Товар». В этой таблице, воспользовавшись средствами поиска, найдём строку с товаром «Творожок детский сладкий». Артикул товара — 14.<br>
                            Теперь перейдём на лист «Движение товаров». Снова воспользуемся фильтром по столбцу «ID магазина», чтобы вывести в таблице только те
                            записи, которые относятся к магазинам Заречного района. В фильтре отметим те ID магазинов, которые были найдены в таблице «Магазин», —
                            M3, M9, M11 и M14. Также применим фильтр к столбцам «Артикул» и «Тип операции», чтобы оставить только записи о продаже
                            товаров по артикулу 14.<br>
                            Далее необходимо посчитать количество упаковок творожка детского сладкого, проданных в магазинах Заречного района. Заметим, что
                            все движения попадают в период с 1 по 10 июня включительно. Скопируем полученную таблицу на отдельный лист.<br>
                            Окончательно, воспользовавшись формулой <b>=СУММ(E2:E5)*0,1</b>, получаем ответ — 48.
                            <br><b>Ответ: 48</b></p>
                   </div>

                   <div class="attraction" id="zad5">
                       <h2>Задача 5</h2>
                       <p>
                            В файле приведён фрагмент базы данных «Продукты» о поставках товаров в магазины районов города. База данных состоит из трёх таблиц.<br>
                            <a href="https://inf-ege.sdamgia.ru/get_file?id=91587" style="text-align:center; display:block;" download>Загрузить</a>
                            Таблица «Движение товаров» содержит записи о поставках товаров в магазины в течение первой декады июня 2021 г., а также информацию о
                            проданных товарах. Поле Тип операции содержит значение Поступление или Продажа, а в соответствующее поле Количество упаковок, шт.
                            занесена информация о том, сколько упаковок товара поступило в магазин или было продано в течение дня. Заголовок таблицы имеет
                            следующий вид.
                            <img src="{{ url_for('static', filename='zad2_3.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                            Используя информацию из приведённой базы данных, определите, сколько литров молока безлактозного было продано в магазинах Октябрьского района
                            за период с 1 по 10 июня включительно.<br>
                            В ответе запишите только число.
                        </p>

                       <input type="radio" name="jobtype" id="jt-webapp" />
                       <label class="lbl-jobtype" for="jt-webapp">Показать решение</label>
                       <p class="text-for-jobtype" id="t-webapp">
                            Открыв файл, перейдём на лист «Магазин». Воспользуемся стандартными средствами редактора Microsoft Excel, требуется отфильтровать
                            записи в таблице, оставив только записи для магазинов Октябрьского района. Для этого включим фильтр.<br>
                            Перейдём на лист «Товар». В этой таблице, воспользовавшись средствами поиска, найдём строку с товаром «Молоко безлактозное». Артикул товара — 2.<br>
                            Теперь перейдём на лист «Движение товаров». Снова воспользуемся фильтром по столбцу «ID магазина», чтобы вывести в таблице только те
                            записи, которые относятся к магазинам Октябрьского района. В фильтре отметим те ID магазинов, которые были найдены в таблице
                            «Магазин», — M1, M5, M6, М10 и M15. Также применим фильтр к столбцам «Артикул» и «Тип операции», чтобы оставить только записи о
                            продаже товаров по артикулу 2.<br>
                            Далее необходимо посчитать количество упаковок молока безлактозного, проданных в магазинах Октябрьского района. Заметим, что все
                            движения попадают в период с 1 по 10 июня включительно. Скопируем полученную таблицу на отдельный лист.<br>
                            Окончательно, воспользовавшись формулой <b>=СУММ(E2:E6)*0,5</b>, получаем ответ — 243.
                            <br><b>Ответ: 243</b></p>
                   </div>

                   <div id="outer">
                       <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="Назад <--"/>
                   </div>
               </div>
           </body>
           </html>
        '''
    return render_template_string(html_content)


slov_otvet_var1 = {}


@app.route('/var_1', methods=['GET', 'POST'])
def var_1():
    if request.method == 'POST':
        var1_1 = request.form.get('var1_1')
        var1_2 = request.form.get('var1_2')

        slov_otvet_var1['Задание 1'] = var1_1
        slov_otvet_var1['Задание 2'] = var1_2

        print(slov_otvet_var1)

    html_content = '''
               <!DOCTYPE html>
               <html lang="ru">
               <head>
                   <meta charset="UTF-8">
                   <meta name="viewport" content="width=device-width, initial-scale=1.0">
                   <meta name="description" content="ЕГЭ. Вариант 1">
                   <title>ЕГЭ. Вариант 1</title>
                   <link rel="stylesheet" href="2.css">

                   <style>
                   body {
                       font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                       margin: 0;
                       padding: 0;
                       color: #444;
                       background: #f4f4f9;
                       line-height: 1.6;
                   }


                   header {
                       background: linear-gradient(#314455, #5085A5);
                       color: #fff;
                       text-align: center;
                       padding: 2rem 0;
                       box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                   }

                   header h1 {
                       margin: 0;
                       font-size: 2.5rem;
                       letter-spacing: 1px;
                   }


                   header p {
                       font-size: 1.2rem;
                       margin-top: 0.5rem;
                   }

                   nav {
                       text-align: center;
                       padding: 0.7rem 0;
                       position: sticky;
                       top: 0;
                       z-index: 1000;
                   }

                   nav a {
                       color: #000000;
                       text-decoration: none;
                       margin: 0 1rem;
                       font-size: 1.1rem;
                       transition: color 0.3s ease;
                   }

                   nav a:hover {
                       color: #DAA520;
                   }



                   .attraction {
                       background: #fff;
                       border-radius: 8px;
                       margin-bottom: 2rem;
                       overflow: hidden;
                       box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                       transition: transform 0.3s ease, box-shadow 0.3s ease;

                   }


                   .attraction h2 {
                       margin: 1rem 0 0.5rem;
                       font-size: 1.8rem;
                       color: #333;
                       text-align: center;
                   }

                   .attraction p {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 50px;

                   }

                   .attraction form {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 37px;

                   }


                   #outer
                   {
                       width:100%;
                       text-align: center;
                   }

                   .text-for-jobtype {
                     display: none;
                   }

                   #jt-webapp:checked~#t-webapp {
                     display: block;
                   }


               </style>
               </head>
               <body>
                   <header>
                       <h1>Вариант 1</h1>
                       <p>ЕГЭ. Информатика</p>
                   </header>


                   <div class="container">
                       <div class="attraction" id="var1">
                            <p>
                               <b>Задание 1</b> Тип № 1 <a href="/zad_1">Прототипы</a><br>
                               На рисунке схема дорог изображена в виде графа, в таблице содержатся сведения о длине этих дорог в километрах. Так как таблицу и схему
                               рисовали независимо друг от друга, нумерация населённых пунктов в таблице никак не связана с буквенными обозначениями на графе. Известно,
                               что длина дороги АГ меньше, чем длина дороги ВГ. Определите длину дороги ЕЖ. В ответе запишите целое число — длину дороги в километрах.<br><br>
                               <img src="{{ url_for('static', filename='var1_1.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                            </p>
                            <form method="POST">
                                <label for="var1_1">Ответ:</label><br>
                                <input type="text" name="var1_1"><br>
                            </form>
                            <hr>

                            <p>
                               <b>Задание 2</b> Тип № 2 <a href="/zad_2">Прототипы</a><br>
                               Логическая функция F задаётся выражением (¬x ∧ ¬y) ∨ (y ≡ z) ∨ ¬w.<br>
                                Дан частично заполненный фрагмент, содержащий <b>неповторяющиеся</b> строки таблицы истинности функции F.<br>
                                Определите, какому столбцу таблицы истинности соответствует каждая из переменных x, y, z, w.<br><br>
                               <img src="{{ url_for('static', filename='var1_2.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               В ответе напишите буквы x, y, z, w в том порядке, в котором идут соответствующие им столбцы (сначала — буква, соответствующая первому
                               столбцу; затем — буква, соответствующая второму столбцу, и т.д.). Буквы в ответе пишите подряд, никаких разделителей между буквами
                               ставить не нужно.
                           </p>
                           <form method="POST">
                                <label for="var1_2">Ответ:</label><br>
                                <input type="text" name="var1_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 3</b> Тип № 3 <a href="/zad_3">Прототипы</a><br>
                               В файле приведён фрагмент базы данных «Продукты» о поставках товаров в магазины районов города. База данных состоит из трёх таблиц.
                               <a href="https://inf-ege.sdamgia.ru/get_file?id=91594" style="text-align:center; display:block;" download>Загрузить</a>
                               Таблица «Движение товаров» содержит записи о поставках товаров в магазины в течение первой декады июня 2021г., а также информацию о
                               проданных товарах. Поле Тип операции содержит значение Поступление или Продажа, а в соответствующее поле Количество упаковок, шт.
                               занесена информация о том, сколько упаковок товара поступило в магазин или было продано в течение дня. Заголовок таблицы имеет следующий вид.
                               <img src="{{ url_for('static', filename='var1_3.png') }}" alt="Схема дорог" style="max-width: 700px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Используя информацию из приведённой базы данных, определите, сколько килограмм макарон спагетти поступило в магазины Первомайского района за период
                               с 1 по 10 июня включительно.<br>
                                В ответе запишите только число.
                           </p>

                           <form method="POST">
                                <label for="var1_3">Ответ:</label><br>
                                <input type="text" name="var1_3"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 4</b> Тип № 4 <a href="/zad_4">Прототипы</a><br>
                               По каналу связи передаются сообщения, содержащие только четыре буквы: А, Б, В, Г; для передачи используется двоичный код, удовлетворяющий
                               условию Фано. Для букв А, Б, В используются такие кодовые слова: А — 0; Б — 110; В — 100.<br>
                                Укажите кратчайшее кодовое слово для буквы Г, при котором код будет допускать однозначное декодирование. Если таких кодов несколько,
                                укажите код с наименьшим числовым значением.<br><br>
                                <b>Примечание</b>. Условие Фано означает, что никакое кодовое слово не является началом другого кодового слова. Это обеспечивает возможность
                                однозначной расшифровки закодированных сообщений.
                           </p>

                           <form method="POST">
                                <label for="var1_4">Ответ:</label><br>
                                <input type="text" name="var1_4"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 5</b> Тип № 5 <a href="/zad_5">Прототипы</a><br>
                               Автомат обрабатывает натуральное число N по следующему алгоритму.<br>
                                1. Строится двоичная запись числа N.<br>
                                2. К этой записи дописываются справа ещё два разряда по следующему правилу: если N чётное, в конец числа (справа)
                                дописывается 10, в противном случае справа дописывается 01. Например, двоичная запись 1001 числа 9 будет преобразована в 100101.<br>
                                Полученная таким образом запись (в ней на два разряда больше, чем в записи исходного числа N) является двоичной записью числа — результата работы данного алгоритма.<br>
                                Укажите максимальное число R, которое не превышает 102 и может являться результатом работы данного алгоритма. В ответе это число запишите в десятичной системе счисления.

                           </p>

                           <form method="POST">
                                <label for="var1_5">Ответ:</label><br>
                                <input type="text" name="var1_5"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 6</b> Тип № 6 <a href="/zad_6">Прототипы</a><br>
                               Исполнитель Черепаха действует на плоскости с декартовой системой координат. В начальный момент Черепаха находится в начале координат,
                               её голова направлена вдоль положительного направления оси ординат, хвост опущен. При опущенном хвосте Черепаха оставляет на поле след
                               в виде линии. В каждый конкретный момент известно положение исполнителя и направление его движения. У исполнителя существует две команды:
                               Вперёд n (где n — целое число), вызывающая передвижение Черепахи на n единиц в том направлении, куда указывает её голова, и
                               Направо m (где m — целое число), вызывающая изменение направления движения на m градусов по часовой стрелке. Запись <b>Повтори
                               k [Команда1 Команда2 … КомандаS]</b> означает, что последовательность из S команд повторится k раз. Черепахе был дан для исполнения
                               следующий алгоритм: <b>Повтори 4 [Вперёд 9 Направо 90 Вперёд 7 Направо 90]</b>.<br>
                               Определите, сколько точек с целочисленными координатами будут находиться внутри области, ограниченной линией, заданной данным алгоритмом.
                               Точки на линии учитывать не следует.

                           </p>
                           <form method="POST">
                                <label for="var1_6">Ответ:</label><br>
                                <input type="text" name="var1_6"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 7</b> Тип № 7 <a href="/zad_7">Прототипы</a><br>
                               Автоматическая фотокамера производит растровые изображения размером 800 х 600 пикселей. При этом объём файла с изображением не может
                               превышать 400 Кбайт, упаковка данных не производится. Какое максимальное количество цветов можно использовать в палитре?
                           </p>
                           <form method="POST">
                                <label for="var1_7">Ответ:</label><br>
                                <input type="text" name="var1_7"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 8</b> Тип № 8 <a href="/zad_8">Прототипы</a><br>
                               Рассматриваются символьные последовательности длины 5 в шестибуквенном алфавите {У, Ч, Е, Н, И, К}. Сколько существует таких
                               последовательностей, которые начинаются с буквы У и заканчиваются буквой К?
                           </p>
                           <form method="POST">
                                <label for="var1_8">Ответ:</label><br>
                                <input type="text" name="var1_8"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 9</b> Тип № 9 <a href="/zad_9">Прототипы</a><br>
                               В каждой строке электронной таблицы записаны шесть натуральных чисел. Определите, сколько в таблице строк, для которых выполнены
                               следующие условия:<br>
                                — в строке встречается ровно четыре различных числа; два из них по два раза, два — по одному;<br>
                                — сумма повторяющихся чисел (без учёта повторений, то есть каждое число входит в сумму один раз) меньше суммы неповторяющихся.<br>
                                В ответе запишите число — количество строк, для которых выполнены эти условия.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=117737" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var1_9">Ответ:</label><br>
                                <input type="text" name="var1_9"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 10</b> Тип № 10 <a href="/zad_10">Прототипы</a><br>
                               С помощью текстового редактора определите, сколько раз, не считая сносок, встречается слово «она» или «Она» в тексте романа в стихах
                               А.С.Пушкина «Евгений Онегин». Другие формы слова «она» учитывать не следует. В ответе укажите только число.
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie10/10_demo.docx" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var1_10">Ответ:</label><br>
                                <input type="text" name="var1_10"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 11</b> Тип № 11 <a href="/zad_11">Прототипы</a><br>
                               При регистрации в компьютерной системе каждому пользователю выдаётся пароль, состоящий из 10 символов и содержащий только символы
                               из 26-символьного набора латинского алфавита. В базе данных для хранения сведений о каждом пользователе отведено одинаковое и
                               минимально возможное целое число байт. При этом используют посимвольное кодирование паролей, все символы кодируют одинаковым и
                               минимально возможным количеством бит. Кроме собственно пароля, для каждого пользователя в системе хранятся дополнительные сведения,
                               для чего выделено целое число байт; это число одно и то же для всех пользователей.<br>
                                Для хранения сведений о 10 пользователях потребовалось 500 байт. Сколько байт выделено для хранения дополнительных сведений об
                                одном пользователе? В ответе запишите только целое число — количество байт.
                           </p>
                           <form method="POST">
                                <label for="var1_11">Ответ:</label><br>
                                <input type="text" name="var1_11"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 12</b> Тип № 12 <a href="/zad_12">Прототипы</a><br>
                               Исполнитель Редактор получает на вход строку цифр и преобразовывает её. Редактор может выполнять две команды, в обеих
                               командах v и w обозначают цепочки цифр.<br>
                                А) заменить (v, w).<br>
                                Эта команда заменяет в строке первое слева вхождение цепочки v на цепочку w. Например,
                                выполнение команды заменить (111, 27) преобразует строку 05111150 в строку 0527150.<br>
                                Если в строке нет вхождений цепочки v, то выполнение команды заменить (v, w) не меняет эту строку.<br>
                                Б) нашлось (v).<br>
                                Эта команда проверяет, встречается ли цепочка v в строке исполнителя Редактор. Если
                                она встречается, то команда возвращает логическое значение «истина», в противном случае возвращает значение «ложь».
                                Строка исполнителя при этом не изменяется.<br>
                                Ниже приведена программа для исполнителя Редактор.<br>
                                НАЧАЛО<br>

                                ПОКА нашлось (19) ИЛИ нашлось (299) ИЛИ нашлось (3999)<br>
                                заменить (19, 2)<br>
                                заменить (299, 3)<br>
                                заменить (3999, 1)<br>
                                КОНЕЦ ПОКА<br>

                                КОНЕЦ
                                На вход этой программе подаётся строка длины 101, состоящая из цифры 1, за которой следуют 100 идущих подряд цифр 9. Какая строка
                                получится в результате применения программы к этой строке?

                           </p>
                           <form method="POST">
                                <label for="var1_12">Ответ:</label><br>
                                <input type="text" name="var1_12"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 13</b> Тип № 13 <a href="/zad_13">Прототипы</a><br>
                               В терминологии сетей TCP/IP маской сети называется двоичное число, определяющее, какая часть IP-адреса узла сети относится к
                               адресу сети, а какая — к адресу самого узла в этой сети. Обычно маска записывается по тем же правилам, что и IP-адрес.
                               Адрес сети получается в результате применения поразрядной конъюнкции к заданному IP-адресу узла и маске.<br>
                                По заданным IP-адресу узла и маске определите адрес сети.<br>
                                IP-адрес узла: 224.9.195.133<br>
                                Маска: 255.255.192.0<br>
                                При записи ответа выберите из приведенных в таблице чисел четыре элемента IP-адреса и запишите в нужном порядке соответствующие им
                                буквы, без использования точек.<br><br>
                                <img src="{{ url_for('static', filename='var1_13.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                           </p>
                           <form method="POST">
                                <label for="var1_13">Ответ:</label><br>
                                <input type="text" name="var1_13"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 14</b> Тип № 14 <a href="/zad_14">Прототипы</a><br>
                               Значение выражения 255 + 514 − 5? записали в системе счисления с основанием 5. Сколько цифр 4 содержится в этой записи?
                           </p>
                           <form method="POST">
                                <label for="var1_14">Ответ:</label><br>
                                <input type="text" name="var1_14"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 15</b> Тип № 15 <a href="/zad_15">Прототипы</a><br>
                               На числовой прямой задан отрезок A. Известно, что формула<br>
                                ((x ∈ A) → (x2 ≤ 81)) ∧ ((y2 ≤ 36) → (y ∈ A))<br>
                                тождественно истинна при любых вещественных x и y. Какую наименьшую длину может иметь отрезок A?
                           </p>
                           <form method="POST">
                                <label for="var1_15">Ответ:</label><br>
                                <input type="text" name="var1_15"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 16</b> Тип № 16 <a href="/zad_16">Прототипы</a><br>
                                Последовательность чисел Падована задается рекуррентным соотношением:<br>
                                F(1) = 1;<br>
                                F(2) = 1;<br>
                                F(3) = 1;<br>
                                F(n) = F(n–3) + F(n–2) при n > 3, где n — натуральное число.<br><br>
                                Чему равно десятое число в последовательности Падована? В ответе запишите только натуральное число.
                           </p>
                           <form method="POST">
                                <label for="var1_16">Ответ:</label><br>
                                <input type="text" name="var1_16"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 17</b> Тип № 17 <a href="/zad_17">Прототипы</a><br>
                                В файле содержится последовательность из 10000 целых положительных чисел. Каждое число не превышает 10000. Определите и запишите в
                                ответе сначала количество пар элементов последовательности, у которых сумма нечётна, а произведение делится на 3, затем максимальную
                                из сумм элементов таких пар. В данной задаче под парой подразумевается два различных элемента последовательности. Порядок элементов в
                                паре не важен.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=91228" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var1_17">Ответ:</label><br>
                                <input type="text" name="var1_17"><br>
                                <input type="text" name="var1_17_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 18</b> Тип № 18 <a href="/zad_18">Прототипы</a><br>
                                Квадрат разлинован на N×N клеток (1 < N < 17). Исполнитель Робот может перемещаться по клеткам, выполняя за одно перемещение
                                одну из двух команд: вправо или вверх. По команде вправо Робот перемещается в соседнюю правую клетку, по команде вверх — в соседнюю
                                верхнюю. При попытке выхода за границу квадрата Робот разрушается. Перед каждым запуском Робота в каждой клетке квадрата лежит монета
                                достоинством от 1 до 100. Посетив клетку, Робот забирает монету с собой; это также относится к начальной и конечной клетке маршрута Робота.
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie18/zadanie18_4.xlsx" style="text-align:center; display:block;" download>Загрузить</a>
                                Откройте файл. Определите максимальную и минимальную денежную сумму, которую может собрать Робот, пройдя из <b>левой нижней</b>
                                клетки в <b>правую верхнюю</b>. В ответ запишите два числа друг за другом без разделительных знаков — сначала максимальную сумму, затем минимальную.<br>
                                Исходные данные представляют собой электронную таблицу размером N×N, каждая ячейка которой соответствует клетке квадрата.<br>
                                <i>Пример входных данных</i>:
                                <img src="{{ url_for('static', filename='var1_18.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                                Для указанных входных данных ответом должна быть пара чисел 35 и 15.
                           </p>
                           <form method="POST">
                                <label for="var1_18">Ответ:</label><br>
                                <input type="text" name="var1_18"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 19</b> Тип № 19 <a href="/zad_19">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди, первый ход делает Петя.
                                За один ход игрок может добавить в кучу один или два камня или увеличить количество камней в куче в три раза. Например, имея кучу из
                                15 камней, за один ход можно получить кучу из 16, 17 или 45 камней. У каждого игрока, чтобы делать ходы, есть неограниченное количество
                                камней. Игра завершается в тот момент, когда количество камней в куче становится не менее 74. Победителем считается игрок, сделавший
                                последний ход, то есть первым получивший кучу, в которой будет 74 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 73.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника. Описать стратегию игрока — значит,
                                описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника.<br>
                                Известно, что Ваня выиграл своим первым ходом после неудачного первого хода Пети. Укажите минимальное значение S, когда
                                такая ситуация возможна.
                           </p>
                           <form method="POST">
                                <label for="var1_19">Ответ:</label><br>
                                <input type="text" name="var1_19"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 20</b> Тип № 20 <a href="/zad_20">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди, первый ход делает Петя.
                                За один ход игрок может добавить в кучу один или два камня или увеличить количество камней в куче в три раза. Например, имея кучу из
                                15 камней, за один ход можно получить кучу из 16, 17 или 45 камней. У каждого игрока, чтобы делать ходы, есть неограниченное количество
                                камней. Игра завершается в тот момент, когда количество камней в куче становится не менее 74. Победителем считается игрок, сделавший
                                последний ход, то есть первым получивший кучу, в которой будет 74 или больше камней. В начальный момент в куче было S камней,
                                1 ≤ S ≤ 73.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника. Описать стратегию игрока — значит,
                                описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника.<br>
                                Найдите три таких значения S, при которых у Пети есть выигрышная стратегия, причём одновременно выполняются два условия:<br>
                                — Петя не может выиграть за один ход;<br>    
                                — Петя может выиграть своим вторым ходом независимо от того, как будет ходить Ваня.<br>
                                Найденные значения запишите в ответе в порядке возрастания без разделительных знаков.
                           </p>
                           <form method="POST">
                                <label for="var1_20">Ответ:</label><br>
                                <input type="text" name="var1_20"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 21</b> Тип № 21 <a href="/zad_21">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди, первый ход делает Петя.
                                За один ход игрок может добавить в кучу один или два камня или увеличить количество камней в куче в три раза. Например, имея кучу из
                                15 камней, за один ход можно получить кучу из 16, 17 или 45 камней. У каждого игрока, чтобы делать ходы, есть неограниченное количество
                                камней. Игра завершается в тот момент, когда количество камней в куче становится не менее 74. Победителем считается игрок, сделавший
                                последний ход, то есть первым получивший кучу, в которой будет 74 или больше камней. В начальный момент в куче было S камней,
                                1 ≤ S ≤ 73.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника. Описать стратегию игрока — значит,
                                описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника.<br>
                                Найдите минимальное значение S, при котором одновременно выполняются два условия:<br>           
                                — у Вани есть выигрышная стратегия, позволяющая ему выиграть первым или вторым ходом при любой игре Пети;<br>
                                — у Вани нет стратегии, которая позволит ему гарантированно выиграть первым ходом.
                           </p>
                           <form method="POST">
                                <label for="var1_21">Ответ:</label><br>
                                <input type="text" name="var1_21"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 22</b> Тип № 22 <a href="/zad_22">Прототипы</a><br>
                                В файле 22_9.xlsx содержится информация о совокупности N вычислительных процессов, которые могут выполняться параллельно или
                                последовательно. Будем говорить, что процесс B зависит от процесса A, если для выполнения процесса B необходимы результаты
                                выполнения процесса A. В этом случае процессы могут выполняться только последовательно.<br>
                                Информация о процессах представлена в файле в виде таблицы. В первой строке таблицы указан идентификатор процесса (ID), во второй
                                строке таблицы — время его выполнения в миллисекундах, в третьей строке перечислены с разделителем «;» ID процессов, от которых
                                зависит данный процесс. Если процесс является независимым, то в таблице указано значение 0.<br>
                                Определите минимальное время, через которое завершится выполнение всей совокупности процессов, при условии, что все независимые
                                друг от друга процессы могут выполняться параллельно.<br>
                                Типовой пример организации данных в файле:<br><br>
                                <img src="{{ url_for('static', filename='var1_22.png') }}" alt="Схема дорог" style="max-width: 650px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br><br>
                                В данном случае независимые процессы 1 и 2 могут выполняться параллельно, при этом процесс 1 завершится через 4 мс, а процесс 2 — через
                                3 мс с момента старта. Процесс 3 может начаться только после завершения обоих процессов 1 и 2, то есть, через 4 мс после старта.
                                Он длится 1 мс и закончится через 4 + 1 = 5 мс после старта. Выполнение процесса 4 может начаться только после завершения процесса 3,
                                то есть через 5 мс. Он длится 7 мс, так что минимальное время завершения всех процессов равно 5 + 7 = 12 мс.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=116466" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var1_22">Ответ:</label><br>
                                <input type="text" name="var1_22"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 23</b> Тип № 23 <a href="/zad_23">Прототипы</a><br>
                                Исполнитель РазДваПять преобразует число на экране.<br>
                                У исполнителя есть три команды, которым присвоены номера.<br>
                                1. Прибавить 1.<br>
                                2. Умножить на 2.<br>
                                3. Прибавить 5.<br>
                                Первая команда увеличивает число на экране на 1, вторая умножает его на 2, третья увеличивает на 5.<br>
                                Программа для исполнителя РазДваПять — это последовательность команд.<br>
                                Сколько существует программ, которые преобразуют исходное число 1 в число 18 и при этом траектория вычислений содержит число 9 и не
                                содержит числа 11?<br>
                                Траектория вычислений — это последовательность результатов выполнения всех команд программы. Например, для программы 312 при исходном
                                числе 4 траектория будет состоять из чисел 9, 10, 20.
                           </p>

                           <form method="POST">
                                <label for="var1_23">Ответ:</label><br>
                                <input type="text" name="var1_23"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 24</b> Тип № 24 <a href="/zad_24">Прототипы</a><br>
                                Текстовый файл состоит не более чем из 106 символов A, B и C. Определите максимальную длину цепочки вида ABABAB...
                                (составленной из фрагментов AB, последний фрагмент может быть неполным).<br>
                                Для выполнения этого задания следует написать программу. Ниже приведён файл, который необходимо обработать с помощью данного алгоритма.
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie24/zadanie24_1.txt" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>

                           <form method="POST">
                                <label for="var1_24">Ответ:</label><br>
                                <input type="text" name="var1_24"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 25</b> Тип № 25 <a href="/zad_25">Прототипы</a><br>
                                Напишите программу, которая ищет среди целых чисел, принадлежащих числовому отрезку [120115; 120200], число, имеющее максимальное
                                количество различных натуральных делителей, если таких чисел несколько — найдите максимальное из них. Выведите на экран количество
                                делителей такого числа и само число.<br>
                                Например, в диапазоне [80; 90] максимальное количество различных натуральных делителей имеет число 90, поэтому для этого диапазона
                                вывод на экране должна содержать следующие значения:<br>
                                12 90
                           </p>

                           <form method="POST">
                                <label for="var1_25">Ответ:</label><br>
                                <input type="text" name="var1_25" style="width: 100px;">
                                <input type="text" name="var1_25_2" style="width: 100px;"><br>
                           </form>
                           <hr>    

                           <p>
                               <b>Задание 26</b> Тип № 26 <a href="/zad_26">Прототипы</a><br>
                                Системный администратор раз в неделю создаёт архив пользовательских файлов. Однако объём диска, куда он помещает архив, может
                                быть меньше, чем суммарный объём архивируемых файлов. Известно, какой объём занимает файл каждого пользователя.<br>
                                По заданной информации об объёме файлов пользователей и свободном объёме на архивном диске определите максимальное число пользователей,
                                чьи файлы можно сохранить в архиве, а также максимальный размер имеющегося файла, который может быть сохранён в архиве, при условии,
                                что сохранены файлы максимально возможного числа пользователей.<br>
                                <b>Входные данные.</b><br>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=71197" style="text-align:center; display:block;" download>Загрузить</a>
                                В первой строке входного файла находятся два числа: S — размер свободного места на диске (натуральное число, не превышающее 10000) и
                                N — количество пользователей (натуральное число, не превышающее 2000). В следующих N строках находятся значения объёмов файлов
                                каждого пользователя (все числа натуральные, не превышающие 100), каждое в отдельной строке.<br>
                                Запишите в ответе два числа: сначала наибольшее число пользователей, чьи файлы могут быть помещены в архив, затем максимальный размер
                                имеющегося файла, который может быть сохранён в архиве, при условии, что сохранены файлы максимально возможного числа пользователей.<br>
                                <i>Пример входного файла:</i><br>
                                100 4<br>
                                80<br>
                                30<br>
                                50<br>
                                40<br>
                                При таких исходных данных можно сохранить файлы максимум двух пользователей. Возможные объёмы
                                этих двух файлов — 30 и 40, 30 и 50 или 40 и 50. Наибольший объём файла из перечисленных
                                пар — 50, поэтому ответ для приведённого примера:<br>
                                2 50

                           </p>

                           <form method="POST">
                                <label for="var1_26">Ответ:</label><br>
                                <input type="text" name="var1_26" style="width: 100px;">
                                <input type="text" name="var1_26_2" style="width: 100px;"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 27</b> Тип № 27 <a href="/zad_27">Прототипы</a><br>
                                На вход программы поступает последовательность из n целых положительных чисел. Рассматриваются все пары элементов последовательности
                                ai и aj, такие, что i < j и ai > aj (первый элемент пары больше второго; i и j — порядковые номера чисел в последовательности
                                входных данных). Среди пар, удовлетворяющих этому условию, необходимо найти и напечатать пару с максимальной суммой элементов,
                                которая делится на m = 120. Если среди найденных пар максимальную сумму имеют несколько, то можно напечатать любую из них.<br>
                                <b>Входные данные.</b>
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie27/28131_A.txt" style="text-align:center; display:block;" download>Файл A</a>
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie27/28131_B.txt" style="text-align:center; display:block;" download>Файл B</a>
                                В первой строке входных данных задаётся количество чисел n (2 ≤ n ≤ 12000).<br>
                                В каждой из последующих n строк записано одно целое положительное число, не превышающее 10000.
                                В качестве результата программа должна напечатать элементы искомой пары. Если таких пар несколько, можно вывести любую из них.
                                Гарантируется, что хотя бы одна такая пара в последовательности есть.<br>
                                <i>Пример организации исходных данных во входном файле:</i><br>
                                6<br>
                                60<br>
                                140<br>
                                61<br>
                                100<br>
                                300<br>
                                59<br>
                                <i>Пример выходных данных для приведённого выше примера входных данных:</i><br>
                                140 100 В ответе укажите четыре числа: сначала искомую пару чисел для файла
                                А (два числа через пробел), затем для файла B (два числа через пробел).
                           </p>

                           <form method="POST">
                                <label for="var1_27">Ответ:</label><br>
                                <input type="text" name="var1_27" style="width: 100px;">
                                <input type="text" name="var1_27_2" style="width: 100px;"><br>
                           </form>
                           <hr>

                            <div id="outer">
                                <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="На главную"/>
                            </div>


                       </div>
                   </div>
               </body>
               </html>
            '''
    return render_template_string(html_content)


@app.route('/var_2')
def var_2():
    html_content = '''
               <!DOCTYPE html>
               <html lang="ru">
               <head>
                   <meta charset="UTF-8">
                   <meta name="viewport" content="width=device-width, initial-scale=1.0">
                   <meta name="description" content="ЕГЭ. Вариант 2">
                   <title>ЕГЭ. Вариант 2</title>
                   <link rel="stylesheet" href="2.css">

                   <style>
                   body {
                       font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                       margin: 0;
                       padding: 0;
                       color: #444;
                       background: #f4f4f9;
                       line-height: 1.6;
                   }


                   header {
                       background: linear-gradient(#314455, #5085A5);
                       color: #fff;
                       text-align: center;
                       padding: 2rem 0;
                       box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                   }

                   header h1 {
                       margin: 0;
                       font-size: 2.5rem;
                       letter-spacing: 1px;
                   }


                   header p {
                       font-size: 1.2rem;
                       margin-top: 0.5rem;
                   }

                   nav {
                       text-align: center;
                       padding: 0.7rem 0;
                       position: sticky;
                       top: 0;
                       z-index: 1000;
                   }

                   nav a {
                       color: #000000;
                       text-decoration: none;
                       margin: 0 1rem;
                       font-size: 1.1rem;
                       transition: color 0.3s ease;
                   }

                   nav a:hover {
                       color: #DAA520;
                   }



                   .attraction {
                       background: #fff;
                       border-radius: 8px;
                       margin-bottom: 2rem;
                       overflow: hidden;
                       box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                       transition: transform 0.3s ease, box-shadow 0.3s ease;

                   }


                   .attraction h2 {
                       margin: 1rem 0 0.5rem;
                       font-size: 1.8rem;
                       color: #333;
                       text-align: center;
                   }

                   .attraction p {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 50px;

                   }

                   .attraction form {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 37px;

                   }


                   #outer
                   {
                       width:100%;
                       text-align: center;
                   }

                   .text-for-jobtype {
                     display: none;
                   }

                   #jt-webapp:checked~#t-webapp {
                     display: block;
                   }


               </style>
               </head>
               <body>
                   <header>
                       <h1>Вариант 2</h1>
                       <p>ЕГЭ. Информатика</p>
                   </header>

                   <div class="container">
                       <div class="attraction" id="var2">
                            <p>
                               <b>Задание 1</b> Тип № 1 <a href="/zad_1">Прототипы</a><br>
                               На рисунке схема дорог N-ского района изображена в виде графа, в таблице содержатся сведения о протяжённости каждой из этих
                               дорог (в километрах). Так как таблицу и схему рисовали независимо друг от друга, то нумерация населённых пунктов в таблице
                               никак не связана с буквенными обозначениями на графе. Определите, какова сумма протяжённостей дорог из пункта Б в пункт Д и из
                               пункта В в пункт Е. В ответе запишите целое число.<br><br>
                               <img src="{{ url_for('static', filename='var2_1.png') }}" alt="Схема дорог" style="max-width: 600px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                            </p>
                            <form method="POST">
                                <label for="var2_1">Ответ:</label><br>
                                <input type="text" name_1="var2_1"><br>
                            </form>
                            <hr>

                            <p>
                               <b>Задание 2</b> Тип № 2 <a href="/zad_2">Прототипы</a><br>
                                Логическая функция F задаётся выражением ((x → y) ≡ (y → z)) ∧ (y ∨ w).<br>
                                Дан частично заполненный фрагмент, содержащий неповторяющиеся строки таблицы истинности функции F.<br>
                                Определите, какому столбцу таблицы истинности соответствует каждая из переменных x, y, z, w.<br><br>
                               <img src="{{ url_for('static', filename='var2_2.png') }}" alt="Схема дорог" style="max-width: 620px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               В ответе напишите буквы x, y, z, w в том порядке, в котором идут соответствующие им столбцы (сначала — буква, соответствующая первому
                               столбцу; затем — буква, соответствующая второму столбцу, и т.д.). Буквы в ответе пишите подряд, никаких разделителей между
                               буквами ставить не нужно.
                           </p>
                           <form method="POST">
                                <label for="var2_2">Ответ:</label><br>
                                <input type="text" name_2="var2_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 3</b> Тип № 3 <a href="/zad_3">Прототипы</a><br>
                               В файле приведён фрагмент базы данных «Продукты» о поставках товаров в магазины районов города. База данных состоит из трёх таблиц.
                               <a href="https://inf-ege.sdamgia.ru/get_file?id=91594" style="text-align:center; display:block;" download>Загрузить</a>
                               Таблица «Движение товаров» содержит записи о поставках товаров в магазины в течение первой декады июня 2021 г., а также информацию
                               о проданных товарах. Поле Тип операции содержит значение Поступление или Продажа, а в соответствующее поле Количество упаковок, шт.
                               занесена информация о том, сколько упаковок товара поступило в магазин или было продано в течение дня. Заголовок таблицы имеет следующий вид.
                               <img src="{{ url_for('static', filename='var2_3.png') }}" alt="Схема дорог" style="max-width: 700px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Используя информацию из приведённой базы данных, определите, сколько рублей потребовалось магазинам Первомайского района для закупки
                               яиц диетических за период с 1 по 10 июня включительно.<br>
                                В ответе запишите только число.
                           </p>

                           <form method="POST">
                                <label for="var2_3">Ответ:</label><br>
                                <input type="text" name_3="var2_3"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 4</b> Тип № 4 <a href="/zad_4">Прототипы</a><br>
                               По каналу связи передаются сообщения, содержащие только шесть букв: А, B, C, D, E, F. Для передачи используется неравномерный
                               двоичный код, удовлетворяющий условию Фано. Для букв A, B, C используются такие кодовые слова: А — 11, B — 101, C — 0. Какова
                               наименьшая возможная суммарная длина всех кодовых слов?<br><br>
                                <b>Примечание</b>. Условие Фано означает, что ни одно кодовое слово не является началом другого кодового слова. Коды,
                                удовлетворяющие условию Фано, допускают однозначное декодирование.
                           </p>

                           <form method="POST">
                                <label for="var2_4">Ответ:</label><br>
                                <input type="text" name_4="var2_4"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 5</b> Тип № 5 <a href="/zad_5">Прототипы</a><br>
                               На вход алгоритма подаётся натуральное число N. Алгоритм строит по нему новое число R следующим образом.<br>
                                1) Строится двоичная запись числа N.<br>
                                2) К этой записи дописываются справа ещё два разряда по следующему правилу:<br>
                                а) если N чётное, в конец числа (справа) дописывается сначала ноль, а затем единица.<br>
                                б) если N нечётное, справа дописывается сначала единица, а затем ноль.<br>
                                Например, двоичная запись 100 числа 4 будет преобразована в 10001, а двоичная запись 111 числа 7 будет преобразована в 11110.<br>
                                Полученная таким образом запись (в ней на два разряда больше, чем в записи исходного числа N) является двоичной записью числа R — результата работы данного алгоритма.<br>
                                Укажите минимальное число R, которое больше 102 и может являться результатом работы данного алгоритма. В ответе это число запишите в десятичной системе счисления.

                           </p>

                           <form method="POST">
                                <label for="var2_5">Ответ:</label><br>
                                <input type="text" name_5="var2_5"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 6</b> Тип № 6 <a href="/zad_6">Прототипы</a><br>
                               Исполнитель Черепаха действует на плоскости с декартовой системой координат. В начальный момент Черепаха находится в начале
                               координат, её голова направлена вдоль положительного направления оси ординат, хвост опущен. При опущенном хвосте Черепаха
                               оставляет на поле след в виде линии. В каждый конкретный момент известно положение исполнителя и направление его движения.
                               У исполнителя существует две команды: Вперёд n (где n — целое число), вызывающая передвижение Черепахи на n единиц
                               в том направлении, куда указывает её голова, и Направо m (где m — целое число), вызывающая изменение направления
                               движения на m градусов по часовой стрелке. Запись <b>Повтори k [Команда1 Команда2 … КомандаS]</b> означает, что последовательность
                               из S команд повторится k раз. Черепахе был дан для исполнения следующий алгоритм: <b>Повтори 4 [Вперёд 8 Направо 90 Вперёд 8 Направо 90]</b>.<br>
                               Определите, сколько точек с целочисленными координатами будут находиться внутри области, ограниченной линией, заданной данным алгоритмом. Точки на линии учитывать не следует.

                           </p>
                           <form method="POST">
                                <label for="var2_6">Ответ:</label><br>
                                <input type="text" name_6="var2_6"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 7</b> Тип № 7 <a href="/zad_7">Прототипы</a><br>
                               Автоматическая фотокамера производит растровые изображения размером 300 на 200 пикселей. При этом объём файла с изображением не
                               может превышать 30 Кбайт, упаковка данных не производится. Какое максимальное количество цветов можно использовать в палитре?
                           </p>
                           <form method="POST">
                                <label for="var2_7">Ответ:</label><br>
                                <input type="text" name_7="var2_7"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 8</b> Тип № 8 <a href="/zad_8">Прототипы</a><br>
                               Рассматриваются символьные последовательности длины 6 в пятибуквенном алфавите {К, А, Т, Е, Р}. Сколько существует таких
                               последовательностей, которые начинаются с буквы Р и заканчиваются буквой К?
                           </p>
                           <form method="POST">
                                <label for="var2_8">Ответ:</label><br>
                                <input type="text" name_8="var2_8"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 9</b> Тип № 9 <a href="/zad_9">Прототипы</a><br>
                                В каждой строке электронной таблицы записаны шесть натуральных чисел.<br>
                                Определите, сколько в таблице строк, для которых выполнены следующие условия:<br>
                                — в строке встречается ровно четыре различных числа: два из них по два раза, два — по одному;<br>
                                — сумма повторяющихся чисел (без учёта повторений, то есть каждое число входит в сумму один раз) больше суммы неповторяющихся.<br>
                                В ответе запишите число — количество строк, для которых выполнены эти условия.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=117751" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var2_9">Ответ:</label><br>
                                <input type="text" name_9="var2_9"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 10</b> Тип № 10 <a href="/zad_10">Прототипы</a><br>
                               С помощью текстового редактора определите, сколько раз, не считая сносок, встречается слово «она» или «Она» в тексте романа
                               в стихах А.С.Пушкина «Евгений Онегин». Другие формы слова «она» учитывать не следует. В ответе укажите только число.
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie10/10_demo.docx" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var2_10">Ответ:</label><br>
                                <input type="text" name_10="var2_10"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 11</b> Тип № 11 <a href="/zad_11">Прототипы</a><br>
                               При регистрации в компьютерной системе каждому пользователю выдаётся пароль, состоящий из 15 символов и содержащий только символы из
                               6-символьного набора: А, В, С, D, Е, F. В базе данных для хранения сведений о каждом пользователе отведено одинаковое и минимально
                               возможное целое число байт. При этом используют посимвольное кодирование паролей, все символы кодируют одинаковым и минимально
                               возможным количеством бит. Кроме собственно пароля, для каждого пользователя в системе хранятся дополнительные сведения, для
                               чего выделено целое число байт; это число одно и то же для всех пользователей.<br>
                               Для хранения сведений о 50 пользователях потребовалось 1000 байт. Сколько байт выделено для хранения дополнительных сведений об
                               одном пользователе? В ответе запишите только целое число — количество байт.
                           </p>
                           <form method="POST">
                                <label for="var2_11">Ответ:</label><br>
                                <input type="text" name_11="var2_11"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 12</b> Тип № 12 <a href="/zad_12">Прототипы</a><br>
                               Исполнитель Редактор получает на вход строку цифр и преобразовывает её. Редактор может выполнять две команды, в обеих командах v и w
                               обозначают цепочки цифр.<br>
                                заменить (v, w)<br>
                                нашлось (v)<br>
                                Дана программа для исполнителя Редактор:<br>
                                НАЧАЛО<br>
                                ПОКА нашлось (19) ИЛИ нашлось (299) ИЛИ нашлось (3999)<br>
                                ЕСЛИ нашлось (19)<br>
                                ТО заменить (19, 2)<br>
                                КОНЕЦ ЕСЛИ<br>
                                ЕСЛИ нашлось (299)<br>
                                ТО заменить (299, 3)<br>
                                КОНЕЦ ЕСЛИ<br>
                                ЕСЛИ нашлось (3999)<br>
                                ТО заменить (3999, 1)<br>
                                КОНЕЦ ЕСЛИ<br>
                                КОНЕЦ ПОКА<br>
                                КОНЕЦ<br>
                                Какая строка получится в результате применения приведённой ниже программы к строке, состоящей из
                                1 и 100 идущих подряд цифр 9? В ответе запишите полученную строку.

                           </p>
                           <form method="POST">
                                <label for="var2_12">Ответ:</label><br>
                                <input type="text" name_12="var2_12"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 13</b> Тип № 13 <a href="/zad_13">Прототипы</a><br>
                               В терминологии сетей TCP/IP маской сети называется двоичное число, определяющее, какая часть IP-адреса узла сети относится к адресу
                               сети, а какая — к адресу самого узла в этой сети. Обычно маска записывается по тем же правилам, что и IP-адрес. Адрес
                               сети получается в результате применения поразрядной конъюнкции к заданному IP-адресу узла и маске.<br>
                                По заданным IP-адресу узла и маске определите адрес сети.<br>
                                IP-адрес узла: 224.230.250.29<br>
                                Маска: 255.255.240.0<br>
                                При записи ответа выберите из приведённых в таблице чисел четыре элемента
                                IP-адреса и запишите в нужном порядке соответствующие им буквы, без использования точек.<br><br>
                                <img src="{{ url_for('static', filename='var2_13.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                           </p>
                           <form method="POST">
                                <label for="var2_13">Ответ:</label><br>
                                <input type="text" name_13="var2_13"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 14</b> Тип № 14 <a href="/zad_14">Прототипы</a><br>
                               Значение выражения 25^6 + 5^18 − 5? записали в системе счисления с основанием 5. Сколько цифр 4 содержится в этой записи?
                           </p>
                           <form method="POST">
                                <label for="var2_14">Ответ:</label><br>
                                <input type="text" name_14="var2_14"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 15</b> Тип № 15 <a href="/zad_15">Прототипы</a><br>
                                Для какого наибольшего целого неотрицательного числа A выражение<br>
                                (y + 2x ≠ 48) ∨ (A < x) ∨ (A < y)<br>
                                тождественно истинно, то есть принимает значение 1 при любых целых неотрицательных x и y?
                           </p>
                           <form method="POST">
                                <label for="var2_15">Ответ:</label><br>
                                <input type="text" name_15="var2_15"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 16</b> Тип № 16 <a href="/zad_16">Прототипы</a><br>
                                Последовательность чисел Падована задается рекуррентным соотношением:<br>
                                F(1) = 1;<br>
                                F(2) = 1;<br>
                                F(3) = 1;<br>
                                F(n) = F(n–3) + F(n–2) при n > 3, где n — натуральное число.<br>
                                Чему равно двенадцатое число в последовательности Падована? В ответе запишите только натуральное число.
                           </p>
                           <form method="POST">
                                <label for="var2_16">Ответ:</label><br>
                                <input type="text" name_16="var2_16"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 17</b> Тип № 17 <a href="/zad_17">Прототипы</a><br>
                                В файле содержится последовательность из 10000 целых положительных чисел. Каждое число не превышает 10000. Определите и
                                запишите в ответе сначала количество пар элементов последовательности, у которых сумма нечётна, а произведение делится на 5,
                                затем максимальную из сумм элементов таких пар. В данной задаче под парой подразумевается два различных элемента последовательности.
                                Порядок элементов в паре не важен.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=91227" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var2_17">Ответ:</label><br>
                                <input type="text" name="var2_17"><br>
                                <input type="text" name_17="var2_17_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 18</b> Тип № 18 <a href="/zad_18">Прототипы</a><br>
                                Квадрат разлинован на N×N клеток (1 < N < 17). Исполнитель Робот может перемещаться по клеткам, выполняя за одно перемещение одну
                                из двух команд: вправо или вниз. По команде вправо Робот перемещается в соседнюю правую клетку, по команде вниз — в соседнюю нижнюю.
                                При попытке выхода за границу квадрата Робот разрушается. Перед каждым запуском Робота в каждой клетке квадрата лежит монета
                                достоинством от 1 до 100. Посетив клетку, Робот забирает монету с собой; это также относится к начальной и конечной клетке маршрута Робота.
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie18/zadanie18_5.xlsx" style="text-align:center; display:block;" download>Загрузить</a>
                                Откройте файл. Определите максимальную и минимальную денежную сумму, которую может собрать Робот, пройдя из левой верхней клетки в
                                правую нижнюю. В ответ запишите два числа друг за другом без разделительных знаков — сначала максимальную сумму, затем минимальную.<br>
                                Исходные данные представляют собой электронную таблицу размером N×N, каждая ячейка которой соответствует клетке квадрата.<br>
                                <i>Пример входных данных</i>:
                                <img src="{{ url_for('static', filename='var2_18.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                                Для указанных входных данных ответом должна быть пара чисел 41 и 22.
                           </p>
                           <form method="POST">
                                <label for="var2_18">Ответ:</label><br>
                                <input type="text" name_18="var2_18"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 19</b> Тип № 19 <a href="/zad_19">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди, первый ход делает Петя.
                                За один ход игрок может добавить в кучу один камень, добавить в кучу четыре камня или увеличить количество камней в куче в 2 раза.
                                Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 19 или 30 камней. У каждого игрока, чтобы делать ходы,
                                есть неограниченное количество камней. Игра завершается в тот момент, когда количество камней в куче становится не менее 52.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу, в которой будет 52 или больше камней.
                                В начальный момент в куче было S камней, 1 ≤ S ≤ 51.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника.
                                Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника.<br>
                                Известно, что Ваня выиграл своим первым ходом после неудачного первого хода Пети. Укажите минимальное значение S, когда такая ситуация возможна.
                           </p>
                           <form method="POST">
                                <label for="var2_19">Ответ:</label><br>
                                <input type="text" name_19="var2_19"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 20</b> Тип № 20 <a href="/zad_20">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди, первый ход делает Петя.
                                За один ход игрок может добавить в кучу один камень, добавить в кучу четыре камня, или увеличить количество камней в куче в 2 раза.
                                Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 19 или 30 камней. У каждого игрока, чтобы делать ходы, есть
                                неограниченное количество камней. Игра завершается в тот момент, когда количество камней в куче становится не менее 52. Победителем
                                считается игрок, сделавший последний ход, то есть первым получивший кучу, в которой будет 52 или больше камней. В начальный момент
                                в куче было S камней, 1 ≤ S ≤ 51.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника.
                                Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника.<br>
                                Найдите два таких значения S, при которых у Пети есть выигрышная стратегия, причём одновременно выполняются два условия:<br>
                                — Петя не может выиграть за один ход;<br>
                                — Петя может выиграть своим вторым ходом независимо от того, как будет ходить Ваня.<br>
                                Найденные значения запишите в ответе в порядке возрастания без разделительных знаков.
                           </p>
                           <form method="POST">
                                <label for="var2_20">Ответ:</label><br>
                                <input type="text" name_20="var2_20"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 21</b> Тип № 21 <a href="/zad_21">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди, первый ход делает Петя.
                                За один ход игрок может добавить в кучу один камень, добавить в кучу четыре камня, или увеличить количество камней в куче в 2 раза.
                                Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 19 или 30 камней. У каждого игрока, чтобы делать ходы,
                                есть неограниченное количество камней. Игра завершается в тот момент, когда количество камней в куче становится не менее 52.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу, в которой будет 52 или больше камней.
                                В начальный момент в куче было S камней; 1 ≤ S ≤ 51.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника.
                                Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника.<br>
                                Найдите минимальное значение S, при котором одновременно выполняются два условия:<br>
                                — у Вани есть выигрышная стратегия, позволяющая ему выиграть первым или вторым ходом при любой игре Пети;<br>
                                — у Вани нет стратегии, которая позволит ему гарантированно выиграть первым ходом.
                           </p>
                           <form method="POST">
                                <label for="var2_21">Ответ:</label><br>
                                <input type="text" name_21="var2_21"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 22</b> Тип № 22 <a href="/zad_22">Прототипы</a><br>
                                В файле 22_10.xlsx содержится информация о совокупности N вычислительных процессов, которые могут выполняться параллельно
                                или последовательно. Будем говорить, что процесс B зависит от процесса A, если для выполнения процесса B необходимы
                                результаты выполнения процесса A. В этом случае процессы могут выполняться только последовательно.<br>
                                Информация о процессах представлена в файле в виде таблицы. В первой строке таблицы указан идентификатор процесса (ID),
                                во второй строке таблицы — время его выполнения в миллисекундах, в третьей строке перечислены с разделителем
                                «;» ID процессов, от которых зависит данный процесс. Если процесс является независимым, то в таблице указано значение 0.<br>
                                Определите минимальное время, через которое завершится выполнение всей совокупности
                                процессов, при условии, что все независимые друг от друга процессы могут выполняться параллельно.<br>
                                Типовой пример организации данных в файле:<br><br>
                                <img src="{{ url_for('static', filename='var2_22.png') }}" alt="Схема дорог" style="max-width: 650px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br><br>
                                В данном случае независимые процессы 1 и 2 могут выполняться параллельно, при этом процесс 1 завершится через 4 мс, а процесс 2 —
                                через 3 мс с момента старта. Процесс 3 может начаться только после завершения обоих процессов 1 и 2, то есть через 4 мс после старта.
                                Он длится 1 мс и закончится через 4 + 1 = 5 мс после старта. Выполнение процесса 4 может начаться только после завершения
                                процесса 3, то есть, через 5 мс. Он длится 7 мс, так что минимальное время завершения всех процессов равно 5 + 7 = 12 мс.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=116469" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var2_22">Ответ:</label><br>
                                <input type="text" name_22="var2_22"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 23</b> Тип № 23 <a href="/zad_23">Прототипы</a><br>
                                Исполнитель РазДваТри преобразует число на экране.<br>
                                У исполнителя есть три команды, которым присвоены номера.<br>
                                1. Прибавить 1.<br>
                                2. Прибавить 2.<br>
                                3. Умножить на 3.<br>
                                Первая команда увеличивает число на экране на 1, вторая увеличивает его на 2, третья умножает на 3.<br>
                                Программа для исполнителя РазДваТри — это последовательность команд.<br>
                                Сколько существует программ, которые преобразуют исходное число 1 в число 15, и при этом траектория вычислений содержит число 10 и не содержит числа 13?<br>
                                Траектория вычислений — это последовательность результатов выполнения всех команд программы. Например, для программы 312 при исходном числе
                                4 траектория будет состоять из чисел 12, 13, 15.
                           </p>

                           <form method="POST">
                                <label for="var2_23">Ответ:</label><br>
                                <input type="text" name_23="var2_23"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 24</b> Тип № 24 <a href="/zad_24">Прототипы</a><br>
                                Текстовый файл состоит не более чем из 106 символов L, D и R. Определите максимальное количество идущих подряд символов, среди
                                которых каждые два соседних различны.<br>
                                Для выполнения этого задания следует написать программу. Ниже приведён файл, который необходимо обработать с помощью данного алгоритма.
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie24/zadanie24_2.txt" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>

                           <form method="POST">
                                <label for="var2_24">Ответ:</label><br>
                                <input type="text" name_24="var2_24"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 25</b> Тип № 25 <a href="/zad_25">Прототипы</a><br>
                                Напишите программу, которая ищет среди целых чисел, принадлежащих числовому отрезку [201455; 201470], числа, имеющие ровно 4 различных
                                натуральных делителя. Выведите эти четыре делителя для каждого найденного числа в порядке возрастания.
                           </p>

                           <form method="POST">
                                <label for="var2_25">Ответ:</label><br>
                                <input type="text" name_25="var2_25" style="width: 100px;">
                                <input type="text" name_25_2="var2_25_2" style="width: 100px;">
                                <input type="text" name_25_3="var2_25_3" style="width: 100px;">
                                <input type="text" name_25_4="var2_25_4" style="width: 100px;"><br>
                                <input type="text" name_25_5="var2_25_5" style="width: 100px;">
                                <input type="text" name_25_6="var2_25_6" style="width: 100px;">
                                <input type="text" name_25_7="var2_25_7" style="width: 100px;">
                                <input type="text" name_25_8="var2_25_8" style="width: 100px;"><br>
                                <input type="text" name_25_9="var2_25_9" style="width: 100px;">
                                <input type="text" name_25_10="var2_25_10" style="width: 100px;">
                                <input type="text" name_25_11="var2_25_11" style="width: 100px;">
                                <input type="text" name_25_12="var2_25_12" style="width: 100px;"><br>
                                <input type="text" name_25_13="var2_25_13" style="width: 100px;">
                                <input type="text" name_25_14="var2_25_14" style="width: 100px;">
                                <input type="text" name_25_15="var2_25_15" style="width: 100px;">
                                <input type="text" name_25_16="var2_25_16" style="width: 100px;"><br>
                                <input type="text" name_25_17="var2_25_17" style="width: 100px;">
                                <input type="text" name_25_18="var2_25_18" style="width: 100px;">
                                <input type="text" name_25_19="var2_25_19" style="width: 100px;">
                                <input type="text" name_25_20="var2_25_20" style="width: 100px;">
                           </form>
                           <hr>    

                           <p>
                               <b>Задание 26</b> Тип № 26 <a href="/zad_26">Прототипы</a><br>
                                Системный администратор раз в неделю создаёт архив пользовательских файлов. Однако объём диска, куда он помещает архив,
                                может быть меньше, чем суммарный объём архивируемых файлов. Известно, какой объём занимает файл каждого пользователя.<br>
                                По заданной информации об объёме файлов пользователей и свободном объёме на архивном диске определите максимальное число пользователей,
                                чьи файлы можно сохранить в архиве, а также максимальный размер имеющегося файла, который может быть сохранён в архиве, при условии,
                                что сохранены файлы максимально возможного числа пользователей.<br>
                                <b>Входные данные.</b><br>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=71198" style="text-align:center; display:block;" download>Загрузить</a>
                                В первой строке входного файла находятся два числа: S — размер свободного места на диске (натуральное число, не превышающее 10000)
                                и N — количество пользователей (натуральное число, не превышающее 2000). В следующих N строках находятся значения объёмов файлов
                                каждого пользователя (все числа натуральные, не превышающие 100), каждое в отдельной строке.<br>
                                Запишите в ответе два числа: сначала наибольшее число пользователей, чьи файлы могут быть помещены в архив, затем максимальный
                                размер имеющегося файла, который может быть сохранён в архиве, при условии, что сохранены файлы максимально возможного числа пользователей.<br>
                                <i>Пример входного файла:</i><br>
                                100 4<br>
                                80<br>
                                30<br>
                                50<br>
                                40<br>
                                При таких исходных данных можно сохранить файлы максимум двух пользователей. Возможные объёмы этих двух файлов — 30 и 40, 30 и 50 или 40 и 50.
                                Наибольший объём файла из перечисленных пар — 50, поэтому ответ для приведённого примера:<br>
                                2 50

                           </p>

                           <form method="POST">
                                <label for="var2_26">Ответ:</label><br>
                                <input type="text" name_26="var2_26" style="width: 100px;">
                                <input type="text" name_26_2="var2_26_2" style="width: 100px;">
                           </form>
                           <hr>

                           <p>
                               <b>Задание 27</b> Тип № 27 <a href="/zad_27">Прототипы</a><br>
                                На вход программы поступает последовательность из N целых положительных чисел. Рассматриваются все пары различных элементов
                                последовательности (элементы пары не обязаны стоять в последовательности рядом), такие, что ai > aj при i < j ≤ N. Среди пар,
                                удовлетворяющих этому условию, необходимо найти и вывести пару с максимальной суммой элементов, которая делится на 120.
                                Если среди найденных пар максимальную сумму имеют несколько, то можно напечатать любую из них. Если пар заданным условием нет,
                                то программа должна вывести 00.<br>
                                <b>Входные данные.</b>
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie27/28133_A.txt" style="text-align:center; display:block;" download>Файл A</a>
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie27/28133_B.txt" style="text-align:center; display:block;" download>Файл B</a>
                                В первой строке входных данных задаётся количество чисел N (1 ≤ N ≤ 1000). В каждой из последующих N строк записано одно
                                натуральное число, не превышающее 10000.<br>
                                В качестве результата программа должна напечатать элементы искомой пары. Если таких пар несколько, можно вывести любую из них.<br>
                                <i>Пример организации исходных данных во входном файле:</i><br>
                                7<br>
                                1<br>
                                119<br>
                                2<br>
                                118<br>
                                3<br>
                                237<br>
                                123<br>
                                <i>Пример выходных данных для приведённого выше примера входных данных:</i><br>
                                237 123 В ответе укажите четыре числа: сначала значение искомой суммы для файла А (два числа через пробел), затем для файла B (два числа через пробел).
                           </p>

                           <form method="POST">
                                <label for="var1_27">Ответ:</label><br>
                                <input type="text" name_27="var2_27" style="width: 100px;">
                                <input type="text" name_27_2="var2_27_2" style="width: 100px;">
                           </form>
                           <hr>

                           <div id="outer">
                                <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="На главную"/>
                           </div>

                       </div>
                   </div>
               </body>
               </html>
            '''
    return render_template_string(html_content)


@app.route('/var_3')
def var_3():
    html_content = '''
               <!DOCTYPE html>
               <html lang="ru">
               <head>
                   <meta charset="UTF-8">
                   <meta name="viewport" content="width=device-width, initial-scale=1.0">
                   <meta name="description" content="ЕГЭ. Вариант 3">
                   <title>ЕГЭ. Вариант 3</title>
                   <link rel="stylesheet" href="2.css">

                   <style>
                   body {
                       font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                       margin: 0;
                       padding: 0;
                       color: #444;
                       background: #f4f4f9;
                       line-height: 1.6;
                   }


                   header {
                       background: linear-gradient(#314455, #5085A5);
                       color: #fff;
                       text-align: center;
                       padding: 2rem 0;
                       box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                   }

                   header h1 {
                       margin: 0;
                       font-size: 2.5rem;
                       letter-spacing: 1px;
                   }


                   header p {
                       font-size: 1.2rem;
                       margin-top: 0.5rem;
                   }

                   nav {
                       text-align: center;
                       padding: 0.7rem 0;
                       position: sticky;
                       top: 0;
                       z-index: 1000;
                   }

                   nav a {
                       color: #000000;
                       text-decoration: none;
                       margin: 0 1rem;
                       font-size: 1.1rem;
                       transition: color 0.3s ease;
                   }

                   nav a:hover {
                       color: #DAA520;
                   }



                   .attraction {
                       background: #fff;
                       border-radius: 8px;
                       margin-bottom: 2rem;
                       overflow: hidden;
                       box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                       transition: transform 0.3s ease, box-shadow 0.3s ease;

                   }


                   .attraction h2 {
                       margin: 1rem 0 0.5rem;
                       font-size: 1.8rem;
                       color: #333;
                       text-align: center;
                   }

                   .attraction p {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 50px;

                   }

                   .attraction form {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 37px;

                   }


                   #outer
                   {
                       width:100%;
                       text-align: center;
                   }

                   .text-for-jobtype {
                     display: none;
                   }

                   #jt-webapp:checked~#t-webapp {
                     display: block;
                   }


               </style>
               </head>
               <body>
                   <header>
                       <h1>Вариант 3</h1>
                       <p>ЕГЭ. Информатика</p>
                   </header>

                   <div class="container">
                       <div class="attraction" id="var3">
                            <p>
                               <b>Задание 1</b> Тип № 1 <a href="/zad_1">Прототипы</a><br>
                               На рисунке схема дорог N-ского района изображена в виде графа, в таблице содержатся сведения о протяжённости каждой из этих дорог (в километрах).<br><br>
                               <img src="{{ url_for('static', filename='var3_1.png') }}" alt="Схема дорог" style="max-width: 600px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Так как таблицу и схему рисовали независимо друг от друга, то нумерация населённых пунктов в таблице никак не связана с буквенными
                               обозначениями на графе. Определите, какова сумма протяжённостей дорог из пункта Б в пункт В и из пункта Г в пункт Д.<br>
                               В ответе запишите целое число.
                            </p>
                            <form method="POST">
                                <label for="var3_1">Ответ:</label><br>
                                <input type="text" name_1="var3_1"><br>
                            </form>
                            <hr>

                            <p>
                               <b>Задание 2</b> Тип № 2 <a href="/zad_2">Прототипы</a><br>
                                Логическая функция F задаётся выражением ((y → x) ≡ (x → w)) ∧ (z ∨ x).<br>
                                Дан частично заполненный фрагмент, содержащий неповторяющиеся строки таблицы истинности функции F.<br>
                                Определите, какому столбцу таблицы истинности соответствует каждая из переменных x, y, z, w.<br><br>
                               <img src="{{ url_for('static', filename='var3_2.png') }}" alt="Схема дорог" style="max-width: 620px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               В ответе напишите буквы x, y, z, w в том порядке, в котором идут соответствующие им столбцы (сначала — буква, соответствующая первому
                               столбцу; затем — буква, соответствующая второму столбцу, и т.д.). Буквы в ответе пишите подряд, никаких разделителей между
                               буквами ставить не нужно.
                           </p>
                           <form method="POST">
                                <label for="var3_2">Ответ:</label><br>
                                <input type="text" name_2="var3_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 3</b> Тип № 3 <a href="/zad_3">Прототипы</a><br>
                               В файле приведён фрагмент базы данных «Продукты» о поставках товаров в магазины районов города. База данных состоит из трёх таблиц.
                               <a href="https://inf-ege.sdamgia.ru/get_file?id=91594" style="text-align:center; display:block;" download>Загрузить</a>
                               Таблица «Движение товаров» содержит записи о поставках товаров в магазины в течение первой декады июня 2021 г., а также информацию о
                               проданных товарах. Поле Тип операции содержит значение Поступление или Продажа, а в соответствующее поле Количество упаковок, шт.
                               занесена информация о том, сколько упаковок товара поступило в магазин или было продано в течение дня. Заголовок таблицы имеет следующий вид.
                               <img src="{{ url_for('static', filename='var3_3.png') }}" alt="Схема дорог" style="max-width: 800px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Используя информацию из приведённой базы данных, определите, сколько рублей потребовалось магазинам Заречного района для закупки чечевицы
                               красной за период с 1 по 10 июня включительно.<br>
                                В ответе запишите только число.
                           </p>

                           <form method="POST">
                                <label for="var3_3">Ответ:</label><br>
                                <input type="text" name_3="var3_3"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 4</b> Тип № 4 <a href="/zad_4">Прототипы</a><br>
                               По каналу связи передаются сообщения, содержащие только шесть букв: А, B, C, D, E, F. Для передачи используется неравномерный
                               двоичный код, удовлетворяющий условию Фано. Для букв A, B, C используются такие кодовые слова: А — 00, B — 010, C — 1. Какова
                               наименьшая возможная суммарная длина всех кодовых слов?<br>
                                <b>Примечание</b>. Условие Фано означает, что ни одно кодовое слово не является началом другого кодового слова. Коды,
                                удовлетворяющие условию Фано, допускают однозначное декодирование.
                           </p>

                           <form method="POST">
                                <label for="var3_4">Ответ:</label><br>
                                <input type="text" name_4="var3_4"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 5</b> Тип № 5 <a href="/zad_5">Прототипы</a><br>
                               Автомат обрабатывает натуральное число N > 1 по следующему алгоритму.<br>
                                1. Строится двоичная запись числа N.<br>
                                2. Последняя цифра двоичной записи удаляется.<br>
                                3. Если исходное число N было нечётным, в конец записи (справа) дописываются цифры 10, если чётным — 01.<br>
                                4. Результат переводится в десятичную систему и выводится на экран.<br>
                                Пример. Дано число N = 13. Алгоритм работает следующим образом.<br>
                                1. Двоичная запись числа N: 1101.<br>
                                2. Удаляется последняя цифра, новая запись: 110.<br>
                                3. Исходное число нечётно, дописываются цифры 10, новая запись: 11010.<br>
                                4. На экран выводится число 26.<br>
                                Какое число нужно ввести в автомат, чтобы в результате получилось 2018?

                           </p>

                           <form method="POST">
                                <label for="var3_5">Ответ:</label><br>
                                <input type="text" name_5="var3_5"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 6</b> Тип № 6 <a href="/zad_6">Прототипы</a><br>
                               Исполнитель Черепаха действует на плоскости с декартовой системой координат. В начальный момент Черепаха находится в начале
                               координат, её голова направлена вдоль положительного направления оси ординат, хвост опущен. При опущенном хвосте Черепаха
                               оставляет на поле след в виде линии. В каждый конкретный момент известно положение исполнителя и направление его движения.
                               У исполнителя существует две команды: Вперёд n (где n — целое число), вызывающая передвижение Черепахи на n единиц в том направлении,
                               куда указывает её голова, и Направо m (где m — целое число), вызывающая изменение направления движения на m градусов по часовой стрелке.
                               Запись <b>Повтори k [Команда1 Команда2 … КомандаS]</b> означает, что последовательность из S команд повторится k раз. Черепахе был дан для
                               исполнения следующий алгоритм: <b>Повтори 4 [Вперёд 10 Направо 60 Вперёд 10 Направо 120]</b>.<br>
                                Определите, сколько точек с целочисленными координатами будут находиться внутри области, ограниченной линией, заданной данным алгоритмом.
                                Точки на линии учитывать не следует.

                           </p>
                           <form method="POST">
                                <label for="var3_6">Ответ:</label><br>
                                <input type="text" name_6="var3_6"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 7</b> Тип № 7 <a href="/zad_7">Прототипы</a><br>
                               Автоматическая фотокамера производит растровые изображения размером 600 на 450 пикселей. При этом объём файла с изображением
                               не может превышать 90 Кбайт, упаковка данных не производится. Какое максимальное количество цветов можно использовать в палитре?
                           </p>
                           <form method="POST">
                                <label for="var3_7">Ответ:</label><br>
                                <input type="text" name_7="var3_7"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 8</b> Тип № 8 <a href="/zad_8">Прототипы</a><br>
                               Алексей составляет таблицу кодовых слов для передачи сообщений, каждому сообщению соответствует своё кодовое слово.
                               В качестве кодовых слов Алексей использует 5-буквенные слова, в которых есть только буквы A, B, C, X, причём буква
                               X может появиться только на последнем месте или не появиться вовсе. Сколько различных кодовых слов может использовать Алексей?
                           </p>
                           <form method="POST">
                                <label for="var3_8">Ответ:</label><br>
                                <input type="text" name_8="var3_8"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 9</b> Тип № 9 <a href="/zad_9">Прототипы</a><br>
                                В каждой строке электронной таблицы записаны пять целых положительных чисел. Определите, сколько в таблице строк, для
                                которых выполнены следующие условия:<br>
                                — все числа в строке различны;<br>
                                — нечётных чисел больше, чем чётных;<br>
                                — сумма нечётных чисел меньше суммы чётных.<br>
                                В ответе запишите число — количество строк, для которых выполнены эти условия.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=122436" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var2_9">Ответ:</label><br>
                                <input type="text" name_9="var2_9"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 10</b> Тип № 10 <a href="/zad_10">Прототипы</a><br>
                               С помощью текстового редактора определите, сколько раз, не считая сносок, встречается слово «она» или «Она» в тексте романа в
                               стихах А.С.Пушкина «Евгений Онегин». Другие формы слова «она» учитывать не следует. В ответе укажите только число.
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie10/10_demo.docx" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var3_10">Ответ:</label><br>
                                <input type="text" name_10="var3_10"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 11</b> Тип № 11 <a href="/zad_11">Прототипы</a><br>
                               При регистрации в компьютерной системе каждому пользователю выдаётся пароль, состоящий из 9 символов и содержащий только символы
                               из 26-символьного набора прописных латинских букв. В базе данных для хранения сведений о каждом пользователе отведено одинаковое
                               и минимально возможное целое число байт. При этом используют посимвольное кодирование паролей, все символы кодируют одинаковым
                               и минимально возможным количеством бит. Кроме собственно пароля, для каждого пользователя в системе хранятся дополнительные сведения,
                               для чего выделено целое число байт; это число одно и то же для всех пользователей.<br>
                               Для хранения сведений о 20 пользователях потребовалось 400 байт. Сколько байт выделено для хранения дополнительных сведений об
                               одном пользователе? В ответе запишите только целое число — количество байт.
                           </p>
                           <form method="POST">
                                <label for="var3_11">Ответ:</label><br>
                                <input type="text" name_11="var3_11"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 12</b> Тип № 12 <a href="/zad_12">Прототипы</a><br>
                               Исполнитель Редактор получает на вход строку цифр и преобразовывает её. Редактор может выполнять две команды, в обеих командах
                               v и w обозначают цепочки цифр.<br>
                                А) заменить (v, w).<br>
                                Эта команда заменяет в строке первое слева вхождение цепочки v на цепочку w. Например,
                                выполнение команды заменить (111, 27) преобразует строку 05111150 в строку 0527150.<br>
                                Если в строке нет вхождений цепочки v, то выполнение команды заменить (v, w) не меняет эту строку.<br>
                                Б) нашлось (v).<br>
                                Эта команда проверяет, встречается ли цепочка v в строке исполнителя Редактор. Если она встречается,
                                то команда возвращает логическое значение «истина», в противном случае возвращает значение «ложь». Строка исполнителя при этом не изменяется.<br>
                                Какая строка получится в результате применения приведённой ниже программы к строке, состоящей из 69 идущих подряд цифр 8? В ответе запишите полученную строку.<br>
                                НАЧАЛО<br>
                                ПОКА нашлось (3333) ИЛИ нашлось (8888)<br>
                                ЕСЛИ нашлось (3333)<br>
                                ТО заменить (3333, 88)<br>
                                ИНАЧЕ заменить (8888, 33)<br>
                                КОНЕЦ ЕСЛИ<br>
                                КОНЕЦ ПОКА<br>
                                КОНЕЦ

                           </p>
                           <form method="POST">
                                <label for="var3_12">Ответ:</label><br>
                                <input type="text" name_12="var3_12"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 13</b> Тип № 13 <a href="/zad_13">Прототипы</a><br>
                               В терминологии сетей TCP/IP маской сети называется двоичное число, определяющее, какая часть IP-адреса узла сети относится к
                               адресу сети, а какая — к адресу самого узла в этой сети. Обычно маска записывается по тем же правилам, что и IP-адрес. Адрес сети
                               получается в результате применения поразрядной конъюнкции к заданному IP-адресу узла и маске. По заданным IP-адресу узла и маске
                               определите адрес сети.<br>
                                IP-адрес узла: 224.120.249.18<br>
                                Маска: 255.255.240.0<br>
                                При записи ответа выберите из приведённых в таблице чисел четыре элемента IP-адреса и запишите в нужном порядке соответствующие им буквы,
                                без использования точек.<br><br>
                                <img src="{{ url_for('static', filename='var3_13.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                           </p>
                           <form method="POST">
                                <label for="var3_13">Ответ:</label><br>
                                <input type="text" name_13="var3_13"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 14</b> Тип № 14 <a href="/zad_14">Прототипы</a><br>
                               Сколько единиц в двоичной записи числа, являющимся результатом следующего выражения?<br>
                                414 + 232 − 4.
                           </p>
                           <form method="POST">
                                <label for="var3_14">Ответ:</label><br>
                                <input type="text" name_14="var3_14"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 15</b> Тип № 15 <a href="/zad_15">Прототипы</a><br>
                                Для какого наименьшего целого неотрицательного числа A выражение<br>
                                (2x + 3y > 30) ∨ (x + y ≤ A)<br>
                                тождественно истинно при любых целых неотрицательных x и y?
                           </p>
                           <form method="POST">
                                <label for="var3_15">Ответ:</label><br>
                                <input type="text" name_15="var3_15"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 16</b> Тип № 16 <a href="/zad_16">Прототипы</a><br>
                                Алгоритм вычисления значения функции F(n), где n — натуральное число, задан следующими соотношениями:<br>
                                F(1) = 1;<br>
                                F(2) = 1;<br>
                                F(n) = F(n–1) * n − 2 * F(n–2) при n > 2.<br>
                                Чему равно значение функции F(6)? В ответе запишите только натуральное число.
                           </p>
                           <form method="POST">
                                <label for="var3_16">Ответ:</label><br>
                                <input type="text" name_16="var3_16"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 17</b> Тип № 17 <a href="/zad_17">Прототипы</a><br>
                                В файле содержится последовательность из 10000 целых положительных чисел. Каждое число не превышает 10000. Определите и запишите
                                в ответе сначала количество пар элементов последовательности, у которых сумма элементов кратна 7, затем максимальную из сумм
                                элементов таких пар. В данной задаче под парой подразумевается два различных элемента последовательности. Порядок элементов в паре не важен.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=91226" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var3_17">Ответ:</label><br>
                                <input type="text" name="var3_17"><br>
                                <input type="text" name_17="var3_17_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 18</b> Тип № 18 <a href="/zad_18">Прототипы</a><br>
                                Квадрат разлинован на N×N клеток (1 < N < 17). Исполнитель Робот может перемещаться по клеткам, выполняя за одно перемещение
                                одну из двух команд: вправо или вверх. По команде вправо Робот перемещается в соседнюю правую клетку, по команде вверх — в соседнюю
                                верхнюю. При попытке выхода за границу квадрата Робот разрушается. Перед каждым запуском Робота в каждой клетке квадрата лежит
                                монета достоинством от 1 до 100. Посетив клетку, Робот забирает монету с собой; это также относится к начальной и конечной клетке
                                маршрута Робота.
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie18/zadanie18_5.xlsx" style="text-align:center; display:block;" download>Загрузить</a>
                                Откройте файл. Определите максимальную и минимальную денежную сумму, которую может собрать Робот, пройдя из левой нижней клетки в
                                правую верхнюю. В ответ запишите два числа друг за другом без разделительных знаков — сначала максимальную сумму, затем минимальную.<br>
                                Исходные данные представляют собой электронную таблицу размером N×N, каждая ячейка которой соответствует клетке квадрата.<br>
                                <i>Пример входных данных</i>:
                                <img src="{{ url_for('static', filename='var3_18.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                                Для указанных входных данных ответом должна быть пара чисел 35 и 15.
                           </p>
                           <form method="POST">
                                <label for="var3_18">Ответ:</label><br>
                                <input type="text" name_18="var3_18"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 19</b> Тип № 19 <a href="/zad_19">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди, первый ход делает
                                Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество камней в куче в три раза. Например,
                                имея кучу из 10 камней, за один ход можно получить кучу из 11, 12 или 30 камней. У каждого игрока, чтобы делать ходы, есть
                                неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче превышает 54.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу,
                                в которой будет 55 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 54.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых
                                ходах противника. Описать стратегию игрока — значит, описать, какой ход он должен
                                сделать в любой ситуации, которая ему может встретиться при различной игре противника.<br>
                                Известно, что Ваня выиграл своим первым ходом после неудачного первого хода Пети.
                                Укажите минимальное значение S, когда такая ситуация возможна.<br>
                           </p>
                           <form method="POST">
                                <label for="var3_19">Ответ:</label><br>
                                <input type="text" name_19="var3_19"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 20</b> Тип № 20 <a href="/zad_20">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 10 камней, за один ход можно получить кучу из 11, 12 или
                                30 камней. У каждого игрока, чтобы делать ходы, есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче превышает 54. Победителем считается игрок,
                                сделавший последний ход, то есть первым получивший кучу, в которой будет 55 или больше камней.
                                В начальный момент в куче было S камней, 1 ≤ S ≤ 54.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника.
                                Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации,
                                которая ему может встретиться при различной игре противника.<br>
                                Найдите три таких значения S, при которых у Пети есть выигрышная
                                стратегия, причём одновременно выполняются два условия:<br>
                                — Петя не может выиграть за один ход;<br>
                                — Петя может выиграть своим вторым ходом независимо от того, как будет ходить Ваня.<br>
                                Найденные значения запишите в ответе в порядке возрастания без разделительных знаков.
                           </p>
                           <form method="POST">
                                <label for="var3_20">Ответ:</label><br>
                                <input type="text" name_20="var3_20"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 21</b> Тип № 21 <a href="/zad_21">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 10 камней, за один ход можно получить кучу из 11, 12 или 30
                                камней. У каждого игрока, чтобы делать ходы, есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче превышает 54.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший
                                кучу, в которой будет 55 или больше камней.
                                В начальный момент в куче было S камней, 1 ≤ S ≤ 54.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может
                                выиграть при любых ходах противника. Описать стратегию игрока — значит, описать,
                                какой ход он должен сделать в любой ситуации, которая ему может встретиться
                                при различной игре противника.<br>
                                Найдите минимальное значение S, при котором одновременно выполняются два условия:<br>
                                — у Вани есть выигрышная стратегия, позволяющая ему выиграть первым или вторым ходом при любой игре Пети;<br>
                                — у Вани нет стратегии, которая позволит ему гарантированно выиграть первым ходом.
                           </p>
                           <form method="POST">
                                <label for="var2_21">Ответ:</label><br>
                                <input type="text" name_21="var2_21"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 22</b> Тип № 22 <a href="/zad_22">Прототипы</a><br>
                                В файле 22_11.xlsx содержится информация о совокупности N вычислительных процессов, которые могут выполняться
                                параллельно или последовательно. Будем говорить, что процесс B зависит от процесса A, если для выполнения
                                процесса B необходимы результаты выполнения процесса A. В этом случае процессы могут выполняться только последовательно.<br>
                                Информация о процессах представлена в файле в виде таблицы. В первой строке таблицы указан идентификатор процесса (ID),
                                во второй строке таблицы — время его выполнения в миллисекундах, в третьей строке перечислены с разделителем «;» ID процессов,
                                от которых зависит данный процесс. Если процесс является независимым, то в таблице указано значение 0.<br>
                                Определите минимальное время, через которое завершится выполнение всей совокупности процессов, при условии, что все
                                независимые друг от друга процессы могут выполняться параллельно.<br>
                                Типовой пример организации данных в файле:<br><br>
                                <img src="{{ url_for('static', filename='var2_22.png') }}" alt="Схема дорог" style="max-width: 650px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br><br>
                                В данном случае независимые процессы 1 и 2 могут выполняться параллельно, при этом процесс 1 завершится через 4 мс, а процесс
                                2 — через 3 мс с момента старта. Процесс 3 может начаться только после завершения обоих процессов 1 и 2, то есть через 4 мс после
                                старта. Он длится 1 мс и закончится через 4 + 1 = 5 мс после старта. Выполнение процесса 4 может начаться только после завершения
                                процесса 3, то есть через 5 мс. Он длится 7 мс, так что минимальное время завершения всех процессов
                                равно 5 + 7 = 12 мс.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=116475" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var3_22">Ответ:</label><br>
                                <input type="text" name_22="var3_22"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 23</b> Тип № 23 <a href="/zad_23">Прототипы</a><br>
                                Исполнитель РазДваТри преобразует число на экране.<br>
                                У исполнителя есть три команды, которым присвоены номера.<br>
                                1. Прибавить 1.<br>
                                2. Умножить на 2.<br>
                                3. Умножить на 3.<br>
                                Первая команда увеличивает число на экране на 1, вторая умножает его на 2, третья умножает на 3.<br>
                                Программа для исполнителя РазДваТри — это последовательность команд. Сколько существует программ, которые преобразуют исходное число
                                1 в число 50, и при этом траектория вычислений содержит число 14 и не содержит числа 16?<br>
                                Траектория вычислений — это последовательность результатов выполнения всех команд программы. Например,
                                для программы 312 при исходном числе 3 траектория будет состоять из чисел 9, 10, 20.
                           </p>

                           <form method="POST">
                                <label for="var3_23">Ответ:</label><br>
                                <input type="text" name_23="var3_23"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 24</b> Тип № 24 <a href="/zad_24">Прототипы</a><br>
                                Текстовый файл состоит не более чем из 106 символов L, D и R. Определите длину самой длинной последовательности,
                                состоящей из символов L. Хотя бы один символ L находится в последовательности.<br>
                                Для выполнения этого задания следует написать программу. Ниже приведён файл, который необходимо обработать с помощью данного алгоритма.
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie24/zadanie24_2.txt" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>

                           <form method="POST">
                                <label for="var3_24">Ответ:</label><br>
                                <input type="text" name_24="var3_24"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 25</b> Тип № 25 <a href="/zad_25">Прототипы</a><br>
                                Напишите программу, которая ищет среди целых чисел, принадлежащих числовому отрезку [2422000; 2422080], простые числа.
                                Выведите все найденные простые числа в порядке возрастания, слева от каждого числа выведите его номер по порядку,
                                считая, что первое найденное число имеет номер 1, второе — 2 и так далее.
                           </p>

                           <form method="POST">
                                <label for="var3_25">Ответ:</label><br>
                                <input type="text" name_25="var3_25" style="width: 100px;">
                                <input type="text" name_25_2="var3_25_2" style="width: 100px;"><br>
                                <input type="text" name_25_3="var3_25_3" style="width: 100px;">
                                <input type="text" name_25_4="var3_25_4" style="width: 100px;"><br>
                                <input type="text" name_25_5="var3_25_5" style="width: 100px;">
                                <input type="text" name_25_6="var3_25_6" style="width: 100px;"><br>
                                <input type="text" name_25_7="var3_25_7" style="width: 100px;">
                                <input type="text" name_25_8="var3_25_8" style="width: 100px;"><br>
                                <input type="text" name_25_9="var3_25_9" style="width: 100px;">
                                <input type="text" name_25_10="var3_25_10" style="width: 100px;"><br>
                                <input type="text" name_25_11="var3_25_11" style="width: 100px;">
                                <input type="text" name_25_12="var3_25_12" style="width: 100px;"><br>
                           </form>
                           <hr>    

                           <p>
                               <b>Задание 26</b> Тип № 26 <a href="/zad_26">Прототипы</a><br>
                                Системный администратор раз в неделю создаёт архив пользовательских файлов. Однако объём диска, куда он помещает архив,
                                может быть меньше, чем суммарный объём архивируемых файлов. Известно, какой объём занимает файл каждого пользователя.<br>
                                По заданной информации об объёме файлов пользователей и свободном объёме на архивном диске
                                определите максимальное число пользователей, чьи файлы можно сохранить в архиве, а также
                                максимальный размер имеющегося файла, который может быть сохранён в архиве, при условии,
                                что сохранены файлы максимально возможного числа пользователей.<br>
                                <b>Входные данные.</b><br>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=71199" style="text-align:center; display:block;" download>Загрузить</a>
                                В первой строке входного файла находятся два числа: S — размер свободного места на диске (натуральное число,
                                не превышающее 10000) и N — количество пользователей (натуральное число, не превышающее 2000). В следующих N строках находятся
                                значения объёмов файлов каждого пользователя (все числа натуральные, не превышающие 100), каждое в отдельной строке.<br>
                                Запишите в ответе два числа: сначала наибольшее число пользователей, чьи файлы могут быть помещены в архив, затем максимальный
                                размер имеющегося файла, который может быть сохранён в архиве, при условии, что сохранены файлы максимально возможного числа пользователей.<br>
                                <i>Пример входного файла:</i><br>
                                100 4<br>
                                80<br>
                                30<br>
                                50<br>
                                40<br>
                                При таких исходных данных можно сохранить файлы максимум двух пользователей.
                                Возможные объёмы этих двух файлов — 30 и 40, 30 и 50 или 40 и 50.
                                Наибольший объём файла из перечисленных пар — 50, поэтому ответ для приведённого примера:<br>
                                2 50

                           </p>

                           <form method="POST">
                                <label for="var3_26">Ответ:</label><br>
                                <input type="text" name_26="var3_26" style="width: 100px;">
                                <input type="text" name_26_2="var3_26_2" style="width: 100px;">
                           </form>
                           <hr>

                           <p>
                               <b>Задание 27</b> Тип № 27 <a href="/zad_27">Прототипы</a><br>
                                Набор данных состоит из пар натуральных чисел. Необходимо выбрать из каждой пары ровно одно число так,
                                чтобы сумма всех выбранных чисел делилась на 3 и при этом была максимально возможной.<br>
                                <b>Входные данные.</b>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=77472" style="text-align:center; display:block;" download>Файл A</a>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=77473" style="text-align:center; display:block;" download>Файл B</a>
                                Первая строка входного файла содержит число N — общее количество пар в наборе. Каждая из следующих N строк
                                содержит два натуральных числа, не превышающих 10000.<br>
                                <i>Пример организации исходных данных во входном файле:</i><br>
                                6<br>
                                1 3<br>
                                5 10<br>
                                6 9<br>
                                5 4<br>
                                3 3<br>
                                1 1<br>
                                Для указанных данных искомая сумма равна 30.<br>
                                В ответе укажите два числа: сначала значение искомой суммы для файла А, затем для файла B.
                           </p>

                           <form method="POST">
                                <label for="var3_27">Ответ:</label><br>
                                <input type="text" name_27="var3_27" style="width: 100px;">
                                <input type="text" name_27_2="var3_27_2" style="width: 100px;">
                           </form>
                           <hr>

                           <div id="outer">
                                <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="На главную"/>
                           </div>
                       </div>
                   </div>
               </body>
               </html>
            '''
    return render_template_string(html_content)


@app.route('/var_4')
def var_4():
    html_content = '''
               <!DOCTYPE html>
               <html lang="ru">
               <head>
                   <meta charset="UTF-8">
                   <meta name="viewport" content="width=device-width, initial-scale=1.0">
                   <meta name="description" content="ЕГЭ. Вариант 4">
                   <title>ЕГЭ. Вариант 4</title>
                   <link rel="stylesheet" href="2.css">

                   <style>
                   body {
                       font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                       margin: 0;
                       padding: 0;
                       color: #444;
                       background: #f4f4f9;
                       line-height: 1.6;
                   }


                   header {
                       background: linear-gradient(#314455, #5085A5);
                       color: #fff;
                       text-align: center;
                       padding: 2rem 0;
                       box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                   }

                   header h1 {
                       margin: 0;
                       font-size: 2.5rem;
                       letter-spacing: 1px;
                   }


                   header p {
                       font-size: 1.2rem;
                       margin-top: 0.5rem;
                   }

                   nav {
                       text-align: center;
                       padding: 0.7rem 0;
                       position: sticky;
                       top: 0;
                       z-index: 1000;
                   }

                   nav a {
                       color: #000000;
                       text-decoration: none;
                       margin: 0 1rem;
                       font-size: 1.1rem;
                       transition: color 0.3s ease;
                   }

                   nav a:hover {
                       color: #DAA520;
                   }



                   .attraction {
                       background: #fff;
                       border-radius: 8px;
                       margin-bottom: 2rem;
                       overflow: hidden;
                       box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                       transition: transform 0.3s ease, box-shadow 0.3s ease;

                   }


                   .attraction h2 {
                       margin: 1rem 0 0.5rem;
                       font-size: 1.8rem;
                       color: #333;
                       text-align: center;
                   }

                   .attraction p {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 50px;

                   }

                   .attraction form {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 37px;

                   }


                   #outer
                   {
                       width:100%;
                       text-align: center;
                   }

                   .text-for-jobtype {
                     display: none;
                   }

                   #jt-webapp:checked~#t-webapp {
                     display: block;
                   }


               </style>
               </head>
               <body>
                   <header>
                       <h1>Вариант 4</h1>
                       <p>ЕГЭ. Информатика</p>
                   </header>

                   <div class="container">
                       <div class="attraction" id="var4">
                            <p>
                               <b>Задание 1</b> Тип № 1 <a href="/zad_1">Прототипы</a><br>
                               На рисунке слева изображена схема дорог Н-ского района, в таблице звёздочкой обозначено наличие дороги из одного
                               населённого пункта в другой. Отсутствие звёздочки означает, что такой дороги нет. Определите, какие номера населённых пунктов
                               в таблице могут соответствовать населённым пунктам В и Е на схеме. В ответе запишите<br>
                               эти два номера в возрастающем порядке без пробелов и знаков препинания.<br><br>
                               <img src="{{ url_for('static', filename='var4_1.png') }}" alt="Схема дорог" style="max-width: 600px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                            </p>
                            <form method="POST">
                                <label for="var4_1">Ответ:</label><br>
                                <input type="text" name_1="var4_1"><br>
                            </form>
                            <hr>

                            <p>
                               <b>Задание 2</b> Тип № 2 <a href="/zad_2">Прототипы</a><br>
                                Логическая функция F задаётся выражением ((x → y ) ≡ (z → w)) ∨ (x ∧ w).<br>
                                Дан частично заполненный фрагмент, содержащий неповторяющиеся строки таблицы истинности функции F.<br>
                                Определите, какому столбцу таблицы истинности соответствует каждая из переменных x, y, z, w.<br><br>
                               <img src="{{ url_for('static', filename='var4_2.png') }}" alt="Схема дорог" style="max-width: 620px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               В ответе напишите буквы x, y, z, w в том порядке, в котором идут соответствующие им столбцы (сначала — буква, соответствующая
                               первому столбцу; затем — буква, соответствующая второму столбцу, и т.д.). Буквы в ответе пишите подряд, никаких разделителей
                               между буквами ставить не нужно.
                           </p>
                           <form method="POST">
                                <label for="var4_2">Ответ:</label><br>
                                <input type="text" name_2="var4_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 3</b> Тип № 3 <a href="/zad_3">Прототипы</a><br>
                               В файле приведён фрагмент базы данных «Продукты» о поставках товаров в магазины районов города. База данных состоит из трёх таблиц.
                               <a href="https://inf-ege.sdamgia.ru/get_file?id=91594" style="text-align:center; display:block;" download>Загрузить</a>
                               Таблица «Движение товаров» содержит записи о поставках товаров в магазины в течение первой декады июня 2021 г., а также информацию о
                               проданных товарах. Поле Тип операции содержит значение Поступление или Продажа, а в соответствующее поле Количество упаковок, шт.
                               занесена информация о том, сколько упаковок товара поступило в магазин или было продано в течение дня. Заголовок таблицы имеет следующий вид.
                               <img src="{{ url_for('static', filename='var3_3.png') }}" alt="Схема дорог" style="max-width: 800px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Используя информацию из приведённой базы данных, определите, сколько литров сметаны 15% было продано в магазинах Октябрьского
                               района за период с 1 по 10 июня включительно.<br>
                                В ответе запишите только число. Ответ округлите до десятых.
                           </p>

                           <form method="POST">
                                <label for="var4_3">Ответ:</label><br>
                                <input type="text" name_3="var4_3"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 4</b> Тип № 4 <a href="/zad_4">Прототипы</a><br>
                               По каналу связи передаются сообщения, содержащие только буквы А, Б, В, Г, Д, Е. Для передачи используется неравномерный двоичный код,
                               удовлетворяющий условию Фано; для букв A, Б, В используются такие кодовые слова:<br>А — 1, Б — 010, В — 001.<br>
                                Какова наименьшая возможная суммарная длина всех кодовых слов?<br>
                                <b>Примечание</b>. Условие Фано означает, что ни одно кодовое слово не является началом другого кодового слова.
                                Коды, удовлетворяющие условию Фано, допускают однозначное декодирование.
                           </p>

                           <form method="POST">
                                <label for="var4_4">Ответ:</label><br>
                                <input type="text" name_4="var4_4"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 5</b> Тип № 5 <a href="/zad_5">Прототипы</a><br>
                               Автомат обрабатывает натуральное число N по следующему алгоритму:<br>
                                1. Строится двоичная запись числа N.<br>
                                2. Складываются все цифры полученной двоичной записи. В конец записи (справа) дописывается остаток от деления суммы на 2.<br>
                                3. Предыдущий пункт повторяется для записи с добавленной цифрой.<br>
                                4. Результат переводится в десятичную систему и выводится на экран.<br>
                                Пример. Дано число N = 13. Алгоритм работает следующим образом:<br>
                                1. Двоичная запись числа N: 1101.<br>
                                2. Сумма цифр двоичной записи — 3, остаток от деления на 2 равен 1, новая запись: 11011.<br>
                                3. Сумма цифр полученной записи — 4, остаток от деления на 2 равен 0, новая запись: 110110.<br>
                                4. На экран выводится число 54.<br>
                                Какое наименьшее число, большее 93, может появиться на экране в результате работы автомата?

                           </p>

                           <form method="POST">
                                <label for="var3_5">Ответ:</label><br>
                                <input type="text" name_5="var3_5"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 6</b> Тип № 6 <a href="/zad_6">Прототипы</a><br>
                               Исполнитель Черепаха действует на плоскости с декартовой системой координат. В начальный момент Черепаха находится в начале
                               координат, её голова направлена вдоль положительного направления оси ординат, хвост опущен. При опущенном хвосте Черепаха
                               оставляет на поле след в виде линии. В каждый конкретный момент известно положение исполнителя и направление его движения.
                               У исполнителя существует две команды: Вперёд n (где n — целое число), вызывающая передвижение Черепахи на n единиц в том
                               направлении, куда указывает её голова, и Направо m (где m — целое число), вызывающая изменение направления движения
                               на m градусов по часовой стрелке. Запись <b>Повтори k [Команда1 Команда2 … КомандаS]</b> означает, что последовательность из S
                               команд повторится k раз. Черепахе был дан для исполнения следующий алгоритм: <b>Повтори 5 [Вперёд 7 Направо 120]</b>.<br>
                               Определите, сколько точек с целочисленными координатами будут находиться внутри области, ограниченной линией, заданной данным
                               алгоритмом. Точки на линии учитывать не следует.

                           </p>
                           <form method="POST">
                                <label for="var4_6">Ответ:</label><br>
                                <input type="text" name_6="var4_6"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 7</b> Тип № 7 <a href="/zad_7">Прототипы</a><br>
                               Для хранения произвольного растрового изображения размером 1024 × 1024 пикселей отведено 512 Кбайт памяти, при этом для каждого
                               пикселя хранится двоичное число — код цвета этого пикселя. Для каждого пикселя для хранения кода выделено одинаковое количество бит.
                               Сжатие данных не производится. Какое максимальное количество цветов можно использовать в изображении?
                           </p>
                           <form method="POST">
                                <label for="var4_7">Ответ:</label><br>
                                <input type="text" name_7="var4_7"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 8</b> Тип № 8 <a href="/zad_8">Прототипы</a><br>
                               Игорь составляет таблицу кодовых слов для передачи сообщений, каждому сообщению соответствует своё кодовое слово. В качестве кодовых
                               слов Игорь использует 5-буквенные слова, в которых есть только буквы П, И, Р, причём буква П появляется ровно 1 раз. Каждая из
                               других допустимых букв может встречаться в кодовом слове любое количество раз или не встречаться совсем. Сколько различных кодовых
                               слов может использовать Игорь?
                           </p>
                           <form method="POST">
                                <label for="var4_8">Ответ:</label><br>
                                <input type="text" name_8="var4_8"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 9</b> Тип № 9 <a href="/zad_9">Прототипы</a><br>
                                В каждой строке электронной таблицы записаны четыре натуральных числа. Определите, сколько в таблице таких четвёрок, из которых
                                можно выбрать три числа, которые не могут быть сторонами никакого треугольника, в том числе вырожденного
                                (вырожденным называется треугольник, у которого сумма длин двух сторон равна длине третьей стороны).
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=113564" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var4_9">Ответ:</label><br>
                                <input type="text" name_9="var4_9"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 10</b> Тип № 10 <a href="/zad_10">Прототипы</a><br>
                               С помощью текстового редактора определите, сколько раз, не считая сносок, встречается слово «дом» или «Дом» в тексте романа в стихах А.С.Пушкина
                               «Евгений Онегин». Другие формы слова «дом», такие как «дома», «домой» и т.д., учитывать не следует. В ответе укажите только число.
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie10/10_demo.docx" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var4_10">Ответ:</label><br>
                                <input type="text" name_10="var4_10"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 11</b> Тип № 11 <a href="/zad_11">Прототипы</a><br>
                               При регистрации в компьютерной системе каждому пользователю выдаётся пароль, состоящий из 20 символов и содержащий только символы
                               из 8-символьного набора: А, В, C, D, Е, F, G, H. В базе данных для хранения сведений о каждом пользователе отведено одинаковое
                               минимально возможное целое число байт. При этом используют посимвольное кодирование паролей, все символы кодируют одинаковым
                               минимально возможным количеством бит. Кроме собственно пароля для каждого пользователя в системе хранятся дополнительные сведения,
                               для чего выделено целое число байт, одно и то же для всех пользователей.<br>
                                Для хранения сведений о 20 пользователях потребовалось 400 байт. Сколько байт выделено для хранения дополнительных сведений об
                                одном пользователе? В ответе запишите только целое число — количество байт.
                           </p>
                           <form method="POST">
                                <label for="var4_11">Ответ:</label><br>
                                <input type="text" name_11="var4_11"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 12</b> Тип № 12 <a href="/zad_12">Прототипы</a><br>
                               Исполнитель Редактор получает на вход строку цифр и преобразовывает её. Редактор может выполнять две команды, в обеих командах v и w
                               обозначают цепочки цифр.<br>
                                А) заменить (v, w).<br>
                                Эта команда заменяет в строке первое слева вхождение цепочки v на цепочку w.
                                Например, выполнение команды заменить (555, 63) преобразует строку 12555550 в строку 1263550.<br>
                                Если в строке нет вхождений цепочки v, то выполнение команды заменить (v, w) не меняет эту строку.<br>
                                Б) нашлось (v).<br>
                                Эта команда проверяет, встречается ли цепочка v в строке исполнителя Редактор.
                                Если она встречается, то команда возвращает логическое значение «истина»,
                                в противном случае возвращает значение «ложь». Строка исполнителя при этом не изменяется.<br>
                                Какая строка получится в результате применения приведённой ниже программы к строке, состоящей из 1000 идущих подряд цифр 8?
                                В ответе запишите полученную строку.<br>
                                НАЧАЛО<br>
                                ПОКА нашлось (999) ИЛИ нашлось (888)<br>
                                ЕСЛИ нашлось (888)<br>
                                ТО заменить (888, 9)<br>
                                ИНАЧЕ заменить (999, 8)<br>
                                КОНЕЦ ЕСЛИ<br>
                                КОНЕЦ ПОКА<br>
                                КОНЕЦ

                           </p>
                           <form method="POST">
                                <label for="var4_12">Ответ:</label><br>
                                <input type="text" name_12="var4_12"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 13</b> Тип № 13 <a href="/zad_13">Прототипы</a><br>
                                В терминологии сетей TCP/IP маской сети называется двоичное число, определяющее, какая часть IP-адреса узла сети относится
                                к адресу сети, а какая — к адресу самого узла в этой сети. Обычно маска записывается по тем же правилам, что и IP-адрес.
                                Адрес сети получается в результате применения поразрядной конъюнкции к заданному IP-адресу узла и маске.<br>
                                По заданным IP-адресу узла и маске определите адрес сети.<br>
                                IP-адрес узла: 217.9.191.133<br>
                                Маска: 255.255.192.0<br>
                                При записи ответа выберите из приведенных в таблице чисел четыре элемента
                                IP-адреса и запишите в нужном порядке соответствующие им буквы, без использования точек.<br><br>
                                <img src="{{ url_for('static', filename='var4_13.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                           </p>
                           <form method="POST">
                                <label for="var4_13">Ответ:</label><br>
                                <input type="text" name_13="var4_13"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 14</b> Тип № 14 <a href="/zad_14">Прототипы</a><br>
                               Сколько единиц содержится в двоичной записи значения выражения:<br>
                               4^255 + 2^255 − 255?
                           </p>
                           <form method="POST">
                                <label for="var4_14">Ответ:</label><br>
                                <input type="text" name_14="var4_14"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 15</b> Тип № 15 <a href="/zad_15">Прототипы</a><br>
                                На числовой прямой задан отрезок A. Известно, что формула<br>
                                ((x ∈ A) → (x2 ≤ 100)) ∧ ((x2 ≤ 64) → (x ∈ A))<br>
                                тождественно истинна при любом вещественном x. Какую наибольшую длину может иметь отрезок A?
                           </p>
                           <form method="POST">
                                <label for="var4_15">Ответ:</label><br>
                                <input type="text" name_15="var4_15"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 16</b> Тип № 16 <a href="/zad_16">Прототипы</a><br>
                                Последовательность чисел трибоначчи задается рекуррентным соотношением:<br>
                                F(1) = 0;<br>
                                F(2) = 1;<br>
                                F(3) = 1;<br>
                                F(n) = F(n–3) + F(n–2) + F(n–1) при n > 3, где n — натуральное число.<br>
                                Чему равно одиннадцатое число в последовательности трибоначчи? В ответе запишите только натуральное число.
                           </p>
                           <form method="POST">
                                <label for="var4_16">Ответ:</label><br>
                                <input type="text" name_16="var4_16"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 17</b> Тип № 17 <a href="/zad_17">Прототипы</a><br>
                                В файле содержится последовательность из 10000 целых положительных чисел. Каждое число не превышает 10000. Определите и запишите
                                в ответе сначала количество пар элементов последовательности, для которых произведение элементов не кратно 14, затем
                                максимальную из сумм элементов таких пар. В данной задаче под парой подразумевается два различных элемента последовательности.
                                Порядок элементов в паре не важен.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=91157" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var4_17">Ответ:</label><br>
                                <input type="text" name="var4_17"><br>
                                <input type="text" name_17="var4_17_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 18</b> Тип № 18 <a href="/zad_18">Прототипы</a><br>
                                Квадрат разлинован на N×N клеток (1 < N < 17). Исполнитель Робот может перемещаться по клеткам, выполняя за одно перемещение одну
                                из двух команд: вправо или вниз. По команде вправо Робот перемещается в соседнюю правую клетку, по команде вниз — в соседнюю нижнюю.
                                При попытке выхода за границу квадрата Робот разрушается. Перед каждым запуском Робота в каждой клетке квадрата лежит монета
                                достоинством от 1 до 100. Посетив клетку, Робот забирает монету с собой; это также относится к начальной и конечной клетке маршрута Робота.
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie18/zadanie18_3.xlsx" style="text-align:center; display:block;" download>Загрузить</a>
                                Откройте файл. Определите максимальную и минимальную денежную сумму, которую может собрать Робот, пройдя из левой верхней
                                клетки в правую нижнюю. В ответ запишите два числа друг за другом без разделительных знаков — сначала максимальную сумму, затем минимальную.<br>
                                Исходные данные представляют собой электронную таблицу размером N×N, каждая ячейка которой соответствует клетке квадрата.<br>
                                <i>Пример входных данных</i>:
                                <img src="{{ url_for('static', filename='var4_18.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                                Для указанных входных данных ответом должна быть пара чисел 41 и 22.
                           </p>
                           <form method="POST">
                                <label for="var4_18">Ответ:</label><br>
                                <input type="text" name_18="var4_18"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 19</b> Тип № 19 <a href="/zad_19">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди, первый ход делает
                                Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество камней в куче в три раза.
                                Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45 камней. У каждого игрока, чтобы
                                делать ходы, есть неограниченное количество камней. Игра завершается в тот момент, когда количество камней в куче
                                становится не менее 65. Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу, в
                                которой будет 65 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 64.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника.
                                Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться при различной игре противника.<br>
                                Известно, что Ваня выиграл своим первым ходом после неудачного первого хода Пети. Укажите минимальное значение S, когда такая ситуация возможна.
                           </p>
                           <form method="POST">
                                <label for="var4_19">Ответ:</label><br>
                                <input type="text" name_19="var4_19"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 20</b> Тип № 20 <a href="/zad_20">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45 камней.
                                У каждого игрока, чтобы делать ходы, есть неограниченное количество камней. Игра завершается в тот момент, когда
                                количество камней в куче становится не менее 65. Победителем считается игрок, сделавший последний ход, то есть
                                первым получивший кучу, в которой будет 65 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 64.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых
                                ходах противника. Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации,
                                которая ему может встретиться при различной игре противника.<br>
                                Найдите три таких значения S, при которых у Пети есть выигрышная
                                стратегия, причём одновременно выполняются два условия:<br>
                                — Петя не может выиграть за один ход;<br>
                                — Петя может выиграть своим вторым ходом независимо от того, как будет ходить Ваня.<br>
                                Найденные значения запишите в ответе в порядке возрастания без разделительных знаков.
                           </p>
                           <form method="POST">
                                <label for="var4_20">Ответ:</label><br>
                                <input type="text" name_20="var4_20"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 21</b> Тип № 21 <a href="/zad_21">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45 камней.
                                У каждого игрока, чтобы делать ходы, есть неограниченное количество камней. Игра завершается в тот момент, когда
                                количество камней в куче становится не менее 65. Победителем считается игрок, сделавший последний ход, то есть
                                первым получивший кучу, в которой будет 65 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 64.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при
                                любых ходах противника. Описать стратегию игрока — значит, описать, какой ход он
                                должен сделать в любой ситуации, которая ему может встретиться при различной игре противника.<br>
                                Найдите минимальное значение S, при котором одновременно выполняются два условия:<br>
                                — у Вани есть выигрышная стратегия, позволяющая ему выиграть первым или вторым ходом при любой игре Пети;<br>
                                — у Вани нет стратегии, которая позволит ему гарантированно выиграть первым ходом.
                           </p>
                           <form method="POST">
                                <label for="var4_21">Ответ:</label><br>
                                <input type="text" name_21="var4_21"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 22</b> Тип № 22 <a href="/zad_22">Прототипы</a><br>
                                В файле 22_6.xlsx содержится информация о совокупности N вычислительных процессов, которые могут выполняться параллельно или
                                последовательно. Будем говорить, что процесс B зависит от процесса A, если для выполнения процесса B необходимы результаты
                                выполнения процесса A. В этом случае процессы могут выполняться только последовательно.<br>
                                Информация о процессах представлена в файле в виде таблицы. В первой строке таблицы указан идентификатор
                                процесса (ID), во второй строке таблицы — время его выполнения в миллисекундах, в третьей строке перечислены
                                с разделителем «;» ID процессов, от которых зависит данный процесс.
                                Если процесс является независимым, то в таблице указано значение 0.<br>
                                Определите минимальное время, через которое завершится выполнение всей совокупности
                                процессов, при условии, что все независимые друг от друга процессы могут выполняться параллельно.<br>
                                Типовой пример организации данных в файле:<br><br>
                                <img src="{{ url_for('static', filename='var2_22.png') }}" alt="Схема дорог" style="max-width: 650px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br><br>
                                В данном случае независимые процессы 1 и 2 могут выполняться параллельно, при этом процесс 1 завершится через 4 мс, а процесс 2 —
                                через 3 мс с момента старта. Процесс 3 может начаться только после завершения обоих процессов 1 и 2, то есть через 4 мс после старта.
                                Он длится 1 мс и закончится через 4 + 1 = 5 мс после старта. Выполнение процесса 4 может начаться только после завершения процесса 3,
                                то есть через 5 мс. Он длится 7 мс, так что минимальное время завершения всех процессов равно 5 + 7 = 12 мс.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=116457" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var4_22">Ответ:</label><br>
                                <input type="text" name_22="var4_22"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 23</b> Тип № 23 <a href="/zad_23">Прототипы</a><br>
                                Исполнитель РазДваТри преобразует число на экране.<br>
                                У исполнителя есть три команды, которым присвоены номера.<br>
                                1. Прибавить 1.<br>
                                2. Умножить на 2.<br>
                                3. Умножить на 3.<br>
                                Первая команда увеличивает число на экране на 1, вторая умножает его на 2, третья умножает его на 3.<br>
                                Программа для исполнителя РазДваТри — это последовательность команд.<br>
                                Сколько существует программ, которые преобразуют исходное число 2 в число 44 и при этом
                                траектория вычислений содержит число 13 и не содержит числа 29?<br>
                                Траектория вычислений — это последовательность результатов выполнения всех команд программы.
                                Например, для программы 312 при исходном числе 6 траектория будет состоять из чисел 18, 19, 38.
                           </p>

                           <form method="POST">
                                <label for="var4_23">Ответ:</label><br>
                                <input type="text" name_23="var4_23"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 24</b> Тип № 24 <a href="/zad_24">Прототипы</a><br>
                                Текстовый файл состоит не более чем из 106 символов A, B и C. Определите максимальное количество идущих подряд символов A.<br>
                                Для выполнения этого задания следует написать программу. Ниже приведён файл, который необходимо обработать с помощью данного алгоритма.
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie24/zadanie24_1.txt" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>

                           <form method="POST">
                                <label for="var4_24">Ответ:</label><br>
                                <input type="text" name_24="var4_24"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 25</b> Тип № 25 <a href="/zad_25">Прототипы</a><br>
                                Напишите программу, которая ищет среди целых чисел, принадлежащих числовому отрезку [568 023; 569 230], число, имеющее максимальное
                                количество различных натуральных делителей, если таких чисел несколько — найдите минимальное из них. Выведите на экран
                                количество делителей такого числа и само число.<br>
                                Например, в диапазоне [2; 48] максимальное количество различных натуральных делителей имеет число 48, поэтому для этого
                                диапазона вывод на экране должн содержать следующие значения:<br>
                                10 48
                           </p>

                           <form method="POST">
                                <label for="var4_25">Ответ:</label><br>
                                <input type="text" name_25="var4_25" style="width: 100px;">
                                <input type="text" name_25_2="var4_25_2" style="width: 100px;"><br>
                                <input type="text" name_25_3="var4_25_3" style="width: 100px;">
                                <input type="text" name_25_4="var4_25_4" style="width: 100px;"><br>
                                <input type="text" name_25_5="var4_25_5" style="width: 100px;">
                                <input type="text" name_25_6="var4_25_6" style="width: 100px;"><br>
                                <input type="text" name_25_7="var4_25_7" style="width: 100px;">
                                <input type="text" name_25_8="var4_25_8" style="width: 100px;"><br>
                                <input type="text" name_25_9="var4_25_9" style="width: 100px;">
                                <input type="text" name_25_10="var4_25_10" style="width: 100px;"><br>
                                <input type="text" name_25_11="var4_25_11" style="width: 100px;">
                                <input type="text" name_25_12="var4_25_12" style="width: 100px;"><br>
                           </form>
                           <hr>    

                           <p>
                               <b>Задание 26</b> Тип № 26 <a href="/zad_26">Прототипы</a><br>
                                Системный администратор раз в неделю создаёт архив пользовательских файлов. Однако объём диска, куда он помещает архив,
                                может быть меньше, чем суммарный объём архивируемых файлов. Известно, какой объём занимает файл каждого пользователя.<br>
                                По заданной информации об объёме файлов пользователей и свободном объёме на архивном диске определите максимальное число
                                пользователей, чьи файлы можно сохранить в архиве, а также максимальный размер имеющегося файла, который может быть сохранён
                                в архиве, при условии, что сохранены файлы максимально возможного числа пользователей.<br>
                                <b>Входные данные.</b><br>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=71194" style="text-align:center; display:block;" download>Загрузить</a>
                                В первой строке входного файла находятся два числа: S — размер свободного места на диске (натуральное число,
                                не превышающее 10000) и N — количество пользователей (натуральное число, не превышающее 3000). В следующих N строках находятся
                                значения объёмов файлов каждого пользователя (все числа натуральные, не превышающие 100), каждое в отдельной строке.<br>
                                Запишите в ответе два числа: сначала наибольшее число пользователей, чьи файлы могут
                                быть помещены в архив, затем максимальный размер имеющегося файла, который может быть
                                сохранён в архиве, при условии, что сохранены файлы максимально возможного числа пользователей.<br>
                                <i>Пример входного файла:</i><br>
                                100 4<br>
                                80<br>
                                30<br>
                                50<br>
                                40<br>
                                При таких исходных данных можно сохранить файлы максимум двух пользователей. Возможные объёмы этих двух файлов — 30 и 40, 30 и 50 или 40 и 50.
                                Наибольший объём файла из перечисленных пар — 50, поэтому ответ для приведённого примера:<br>
                                2 50

                           </p>

                           <form method="POST">
                                <label for="var4_26">Ответ:</label><br>
                                <input type="text" name_26="var4_26" style="width: 100px;">
                                <input type="text" name_26_2="var4_26_2" style="width: 100px;">
                           </form>
                           <hr>

                           <p>
                               <b>Задание 27</b> Тип № 27 <a href="/zad_27">Прототипы</a><br>
                                Дана последовательность N целых положительных чисел. Рассматриваются все пары элементов последовательности, разность которых
                                чётна, и в этих парах, по крайней мере, одно из чисел пары делится на 17. Порядок элементов в паре неважен. Среди всех таких
                                пар нужно найти и вывести пару с максимальной суммой элементов. Если одинаковую максимальную сумму имеет несколько пар,
                                можно вывести любую из них. Если подходящих пар в последовательности нет, нужно вывести два нуля.<br>
                                <b>Входные данные.</b>
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie27/27991_A.txt" style="text-align:center; display:block;" download>Файл A</a>
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie27/27991_B.txt" style="text-align:center; display:block;" download>Файл B</a>
                                В первой строке входных данных задаётся количество чисел N (2 ≤ N ≤ 10000).
                                В каждой из последующих N строк записано одно натуральное число, не превышающее 10000.<br>
                                <i>Пример организации исходных данных во входном файле:</i><br>
                                5<br>
                                34<br>
                                12<br>
                                51<br>
                                52<br>
                                51<br>
                                <i>Пример выходных данных для приведённого выше примера входных данных:</i><br>
                                51 51 В ответе укажите четыре числа: сначала значение искомой пары для файла А
                                (два числа через пробел), затем для файла B (два числа через пробел). Числа пар впишите в порядке убывания.
                           </p>

                           <form method="POST">
                                <label for="var4_27">Ответ:</label><br>
                                <input type="text" name_27="var4_27" style="width: 100px;">
                                <input type="text" name_27_2="var4_27_2" style="width: 100px;">
                           </form>
                           <hr>

                           <div id="outer">
                                <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="На главную"/>
                           </div>

                       </div>
                   </div>
               </body>
               </html>
            '''
    return render_template_string(html_content)


@app.route('/var_5')
def var_5():
    html_content = '''
               <!DOCTYPE html>
               <html lang="ru">
               <head>
                   <meta charset="UTF-8">
                   <meta name="viewport" content="width=device-width, initial-scale=1.0">
                   <meta name="description" content="ЕГЭ. Вариант 5">
                   <title>ЕГЭ. Вариант 5</title>
                   <link rel="stylesheet" href="2.css">

                   <style>
                   body {
                       font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                       margin: 0;
                       padding: 0;
                       color: #444;
                       background: #f4f4f9;
                       line-height: 1.6;
                   }


                   header {
                       background: linear-gradient(#314455, #5085A5);
                       color: #fff;
                       text-align: center;
                       padding: 2rem 0;
                       box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                   }

                   header h1 {
                       margin: 0;
                       font-size: 2.5rem;
                       letter-spacing: 1px;
                   }


                   header p {
                       font-size: 1.2rem;
                       margin-top: 0.5rem;
                   }

                   nav {
                       text-align: center;
                       padding: 0.7rem 0;
                       position: sticky;
                       top: 0;
                       z-index: 1000;
                   }

                   nav a {
                       color: #000000;
                       text-decoration: none;
                       margin: 0 1rem;
                       font-size: 1.1rem;
                       transition: color 0.3s ease;
                   }

                   nav a:hover {
                       color: #DAA520;
                   }



                   .attraction {
                       background: #fff;
                       border-radius: 8px;
                       margin-bottom: 2rem;
                       overflow: hidden;
                       box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                       transition: transform 0.3s ease, box-shadow 0.3s ease;

                   }


                   .attraction h2 {
                       margin: 1rem 0 0.5rem;
                       font-size: 1.8rem;
                       color: #333;
                       text-align: center;
                   }

                   .attraction p {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 50px;

                   }

                   .attraction form {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 37px;

                   }


                   #outer
                   {
                       width:100%;
                       text-align: center;
                   }

                   .text-for-jobtype {
                     display: none;
                   }

                   #jt-webapp:checked~#t-webapp {
                     display: block;
                   }


               </style>
               </head>
               <body>
                   <header>
                       <h1>Вариант 5</h1>
                       <p>ЕГЭ. Информатика</p>
                   </header>

                   <div class="container">
                       <div class="attraction" id="var5">
                            <p>
                               <b>Задание 1</b> Тип № 1 <a href="/zad_1">Прототипы</a><br>
                               На рисунке схема дорог Н-ского района изображена в виде графа, в таблице содержатся сведения о длине этих дорог в километрах.<br><br>
                               <img src="{{ url_for('static', filename='var5_1.png') }}" alt="Схема дорог" style="max-width: 600px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Так как таблицу и схему рисовали независимо друг от друга, то нумерация населённых пунктов в таблице никак не связана с
                               буквенными обозначениями на графе. Определите длину дороги из пункта Г в пункт Е.<br>
                               ВНИМАНИЕ! Длины отрезков на схеме не отражают длины дорог.
                            </p>
                            <form method="POST">
                                <label for="var5_1">Ответ:</label><br>
                                <input type="text" name_1="var5_1"><br>
                            </form>
                            <hr>

                            <p>
                               <b>Задание 2</b> Тип № 2 <a href="/zad_2">Прототипы</a><br>
                                Логическая функция F задаётся выражением ((x ∧ y) ∨ (y ∧ z)) ≡ ((x → w) ∧ (w → z)).<br>
                                Дан частично заполненный фрагмент, содержащий неповторяющиеся строки таблицы истинности функции F.<br>
                                Определите, какому столбцу таблицы истинности соответствует каждая из переменных x, y, z, w.<br><br>
                               <img src="{{ url_for('static', filename='var5_2.png') }}" alt="Схема дорог" style="max-width: 620px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               В ответе напишите буквы x, y, z, w в том порядке, в котором идут соответствующие им столбцы (сначала — буква, соответствующая
                               первому столбцу; затем — буква, соответствующая второму столбцу, и т.д.). Буквы в ответе пишите подряд, никаких
                               разделителей между буквами ставить не нужно.
                           </p>
                           <form method="POST">
                                <label for="var5_2">Ответ:</label><br>
                                <input type="text" name_2="var5_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 3</b> Тип № 3 <a href="/zad_3">Прототипы</a><br>
                               В файле приведён фрагмент базы данных «Продукты» о поставках товаров в магазины районов города. База данных состоит из трёх таблиц.
                               <a href="https://inf-ege.sdamgia.ru/get_file?id=91594" style="text-align:center; display:block;" download>Загрузить</a>
                               Таблица «Движение товаров» содержит записи о поставках товаров в магазины в течение первой декады июня 2021 г., а также информацию
                               о проданных товарах. Поле Тип операции содержит значение Поступление или Продажа, а в соответствующее поле Количество упаковок, шт.
                               занесена информация о том, сколько упаковок товара поступило в магазин или было продано в течение дня.
                               Заголовок таблицы имеет следующий вид.
                               <img src="{{ url_for('static', filename='var3_3.png') }}" alt="Схема дорог" style="max-width: 800px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Используя информацию из приведённой базы данных, определите, сколько рублей выручили магазины Октябрьского района от продажи
                               товаров поставщика «Экопродукты» за период с 1 по 10 июня включительно.<br>
                               В ответе запишите только число.
                           </p>

                           <form method="POST">
                                <label for="var5_3">Ответ:</label><br>
                                <input type="text" name_3="var5_3"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 4</b> Тип № 4 <a href="/zad_4">Прототипы</a><br>
                               Все заглавные буквы русского алфавита закодированы неравномерным двоичным кодом, в котором никакое кодовое слово не
                               является началом другого кодового слова. Это условие обеспечивает возможность однозначной расшифровки закодированных
                               сообщений. Известны кодовые слова некоторых букв: Я — 00, Н — 011, З —111. Какое наименьшее число двоичных знаков
                               может содержать код слова БАРАБАН?<br>
                           </p>

                           <form method="POST">
                                <label for="var5_4">Ответ:</label><br>
                                <input type="text" name_4="var5_4"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 5</b> Тип № 5 <a href="/zad_5">Прототипы</a><br>
                                Автомат получает на вход четырёхзначное число. По этому числу строится новое число по следующим правилам.<br>
                                1. Складываются отдельно первая и вторая цифры, вторая и третья цифры, а также третья и четвёртая цифры.<br>
                                2. Из полученных трёх чисел выбираются два наибольших и записываются друг за другом в порядке неубывания без разделителей.<br>
                                <i>Пример</i>. Исходное число: 9575. Суммы: 9 + 5 = 14; 5 + 7 = 12; 7 + 5 = 12. Наибольшие суммы: 14, 12. Результат: 1214.<br>
                                Укажите наименьшее число, при обработке которого автомат выдаёт результат 1418.

                           </p>

                           <form method="POST">
                                <label for="var5_5">Ответ:</label><br>
                                <input type="text" name_5="var5_5"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 6</b> Тип № 6 <a href="/zad_6">Прототипы</a><br>
                               Исполнитель Черепаха действует на плоскости с декартовой системой координат. В начальный момент Черепаха
                               находится в начале координат, её голова направлена вдоль положительного направления оси абсцисс, хвост опущен.
                               При опущенном хвосте Черепаха оставляет на поле след в виде линии. В каждый конкретный момент известно положение
                               исполнителя и направление его движения. У исполнителя существует две команды: Вперёд n (где n — целое число), вызывающая
                               передвижение Черепахи на n единиц в том направлении, куда указывает её голова, и Направо m (где m — целое число),
                               вызывающая изменение направления движения на m градусов по часовой стрелке. Запись <b>Повтори k [Команда1 Команда2 … КомандаS]</b>
                               означает, что последовательность из S команд повторится k раз. Черепахе был дан для исполнения следующий алгоритм:
                               <b>Повтори 4 [Вперёд 6 Направо 150 Вперёд 6 Направо 30]</b>.<br>
                                Определите, сколько точек с целочисленными координатами будут находиться внутри области, ограниченной линией,
                                заданной данным алгоритмом. Точки на линии учитывать не следует.

                           </p>
                           <form method="POST">
                                <label for="var5_6">Ответ:</label><br>
                                <input type="text" name_6="var5_6"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 7</b> Тип № 7 <a href="/zad_7">Прототипы</a><br>
                               Книгу объёмом 1,5 Мбайт записали как аудиокнигу. Запись велась в формате стерео (2 канала) с частотой 32 кГц и разрешением 16 бит.
                               За одну минуту записывалось в среднем 1,5 Кбайт текста. Записанный аудиофайл сжали и разделили на 60 фрагментов со средним
                               размером 25 Мбайт. Определите, на сколько процентов уменьшился размер файла при сжатии. Заголовки и другую служебную информацию
                               не учитывать. В ответе запишите число — округлённый до целого процент сжатия.
                           </p>
                           <form method="POST">
                                <label for="var5_7">Ответ:</label><br>
                                <input type="text" name_7="var5_7"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 8</b> Тип № 8 <a href="/zad_8">Прототипы</a><br>
                               Все 5-буквенные слова, составленные из букв К, О, Р, записаны в алфавитном порядке и пронумерованы. Вот начало списка:<br>
                                1. ККККК<br>
                                2. ККККО<br>
                                3. ККККР<br>
                                4. КККОК<br>
                                ...<br>
                                Запишите слово, которое стоит под номером 182.
                           </p>
                           <form method="POST">
                                <label for="var5_8">Ответ:</label><br>
                                <input type="text" name_8="var5_8"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 9</b> Тип № 9 <a href="/zad_9">Прототипы</a><br>
                                В каждой строке электронной таблицы записаны шесть натуральных чисел.<br>
                                Назовём ячейку таблицы хорошей, если для неё выполняются следующие условия:<br>
                                — число в данной ячейке не встречается в других ячейках этой же строки;<br>
                                — число в данной ячейке ровно 50 раз встречается в других строках таблицы.<br>
                                Определите количество строк таблицы, содержащих хотя бы одну хорошую ячейку.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=128449" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var5_9">Ответ:</label><br>
                                <input type="text" name_9="var5_9"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 10</b> Тип № 10 <a href="/zad_10">Прототипы</a><br>
                                С помощью текстового редактора определите, сколько раз, не считая сносок, встречается слово «всё» или «Всё» в тексте
                                романа в стихах А.С.Пушкина «Евгений Онегин». Другие формы слова «всё» учитывать не следует. В ответе укажите только число.
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie10/10_demo.docx" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var5_10">Ответ:</label><br>
                                <input type="text" name_10="var5_10"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 11</b> Тип № 11 <a href="/zad_11">Прототипы</a><br>
                               При регистрации в компьютерной системе каждому пользователю выдается пароль, состоящий из 15 символов и содержащий
                               только символы Е, Г, Э, 2, 0, 1, 3. Каждый такой пароль в компьютерной программе записывается минимально возможным и
                               одинаковым целым количеством байт (при этом используют посимвольное кодирование и все символы кодируются одинаковым и
                               минимально возможным количеством бит).<br>
                                Определите объем памяти, отводимый этой программой для записи 25 паролей. (Ответ дайте в байтах.)
                           </p>
                           <form method="POST">
                                <label for="var5_11">Ответ:</label><br>
                                <input type="text" name_11="var5_11"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 12</b> Тип № 12 <a href="/zad_12">Прототипы</a><br>
                                Исполнитель Редактор получает на вход строку цифр и преобразует её.<br>
                                Редактор может выполнять две команды, в обеих командах v и w обозначают цепочки цифр.<br>
                                А) заменить (v, w<).<br>
                                Эта команда заменяет в строке первое слева вхождение цепочки v на цепочку w.
                                Например, выполнение команды заменить (111, 27) преобразует строку 05111150 в строку 0527150.<br>
                                Если в строке нет вхождений цепочки v, то выполнение команды заменить (v, w) не меняет эту строку.<br>
                                Б) нашлось (v).<br>
                                Эта команда проверяет, встречается ли цепочка v в строке исполнителя Редактор.
                                Если она встречается, то команда возвращает логическое значение «истина»,
                                в противном случае возвращает значение «ложь». Строка исполнителя при этом не изменяется.<br>
                                Какая строка получится в результате применения приведённой ниже программы к строке, состоящей из
                                85 идущих подряд цифр 9? В ответе запишите полученную строку.<br>
                                НАЧАЛО<br>
                                ПОКА нашлось (666) ИЛИ нашлось (999)<br>
                                ЕСЛИ нашлось (666)<br>
                                ТО заменить (666, 9)<br>
                                ИНАЧЕ заменить (999, 6)<br>
                                КОНЕЦ ЕСЛИ<br>
                                КОНЕЦ ПОКА<br>
                                КОНЕЦ

                           </p>
                           <form method="POST">
                                <label for="var5_12">Ответ:</label><br>
                                <input type="text" name_12="var5_12"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 13</b> Тип № 13 <a href="/zad_13">Прототипы</a><br>
                                В терминологии сетей TCP/IP маской сети называется двоичное число, определяющее, какая часть IP-адреса узла сети относится
                                к адресу сети, а какая — к адресу самого узла в этой сети. При этом в двоичном представлении маски сначала (в старших разрядах)
                                стоят единицы, а затем с некоторого разряда — нули. Обычно маска записывается по тем же правилам, что и IP-адрес, — в виде четырёх байтов,
                                причём каждый байт записывается в виде десятичного числа. Адрес сети получается в результате применения поразрядной конъюнкции к IP-адресу
                                узла и маске.<br>
                                Например, если IP-адрес узла равен 231.32.255.131, а маска равна 255.255.240.0,
                                то адрес сети равен 231.32.240.0.<br>
                                Для узла с IP-адресом 195.227.196.12 адрес сети равен 195.227.192.0.
                                Чему равно наибольшее возможное значение третьего слева байта маски? Ответ запишите в виде десятичного числа.
                           </p>
                           <form method="POST">
                                <label for="var5_13">Ответ:</label><br>
                                <input type="text" name_13="var5_13"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 14</b> Тип № 14 <a href="/zad_14">Прототипы</a><br>
                                Операнды арифметического выражения записаны в системе счисления с основанием 15:<br>
                                97 968x15^15 + 7x233^15.<br>
                                В записи чисел переменной x обозначена неизвестная цифра из алфавита
                                15-ричной системы счисления. Определите наименьшее значение x, при
                                котором значение данного арифметического выражения кратно 14.
                                Для найденного значения x вычислите частное от деления значения
                                арифметического выражения на 14 и укажите его в ответе в десятичной
                                системе счисления. Основание системы счисления указывать не нужно.
                           </p>
                           <form method="POST">
                                <label for="var5_14">Ответ:</label><br>
                                <input type="text" name_14="var5_14"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 15</b> Тип № 15 <a href="/zad_15">Прототипы</a><br>
                                Для какого наименьшего целого неотрицательного числа A выражение<br>
                                (2x + 3y ≠ 60) ∨ (A ≥ x) ∨ (A ≥ y)<br>
                                тождественно истинно при любых целых неотрицательных x и y?
                           </p>
                           <form method="POST">
                                <label for="var5_15">Ответ:</label><br>
                                <input type="text" name_15="var5_15"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 16</b> Тип № 16 <a href="/zad_16">Прототипы</a><br>
                                Алгоритм вычисления значения функции F(n), где n — натуральное число, задан следующими соотношениями:<br>
                                F(1) = 1;<br>
                                F(2) = 1;<br>
                                F(n) = F(n – 2) · (n + 1) при n > 2.<br>
                                Чему равно значение функции F(8)? В ответе запишите только натуральное число.
                           </p>
                           <form method="POST">
                                <label for="var5_16">Ответ:</label><br>
                                <input type="text" name_16="var5_16"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 17</b> Тип № 17 <a href="/zad_17">Прототипы</a><br>
                                В файле содержится последовательность из 10000 целых положительных чисел. Каждое число не превышает 10000.
                                Определите и запишите в ответе сначала количество пар элементов последовательности, у которых сумма элементов кратна 10,
                                затем максимальную из сумм элементов таких пар. В данной задаче под парой подразумевается два различных элемента последовательности.
                                Порядок элементов в паре не важен.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=91233" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var5_17">Ответ:</label><br>
                                <input type="text" name="var5_17"><br>
                                <input type="text" name_17="var5_17_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 18</b> Тип № 18 <a href="/zad_18">Прототипы</a><br>
                                Квадрат разлинован на N×N клеток (1 < N < 17). Исполнитель Робот может перемещаться по клеткам, выполняя за одно перемещение
                                одну из двух команд: вправо или вниз. По команде вправо Робот перемещается в соседнюю правую клетку, по команде вниз — в соседнюю
                                нижнюю. При попытке выхода за границу квадрата Робот разрушается. Перед каждым запуском Робота в каждой клетке квадрата
                                лежит монета достоинством от 1 до 100. Посетив клетку, Робот забирает монету с собой; это также относится к начальной
                                и конечной клетке маршрута Робота.
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie18/zadanie18_7.xlsx" style="text-align:center; display:block;" download>Загрузить</a>
                                Откройте файл. Определите максимальную и минимальную денежную сумму, которую может собрать Робот, пройдя из левой верхней
                                клетки в правую нижнюю. В ответ запишите два числа друг за другом без разделительных знаков — сначала максимальную сумму,
                                затем минимальную.<br>
                                Исходные данные представляют собой электронную таблицу размером N×N, каждая ячейка которой соответствует клетке квадрата.<br>
                                <i>Пример входных данных</i>:
                                <img src="{{ url_for('static', filename='var5_18.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                                Для указанных входных данных ответом должна быть пара чисел 41 и 22.
                           </p>
                           <form method="POST">
                                <label for="var5_18">Ответ:</label><br>
                                <input type="text" name_18="var5_18"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 19</b> Тип № 19 <a href="/zad_19">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежат две кучи камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в одну из куч (по своему выбору) один камень или увеличить
                                количество камней в куче в три раза. Например, пусть в одной куче 10 камней, а в другой — 7 камней; такую позицию в игре
                                будем обозначать (10, 7). Тогда за один ход можно получить любую из четырёх позиций: (11, 7), (30, 7), (10, 8), (10, 21).
                                Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда суммарное количество камней в кучах становится не
                                менее 68. Победителем считается игрок, сделавший последний ход, то есть первым
                                получивший такую позицию, при которой в кучах будет 68 или больше камней.<br>
                                В начальный момент в первой куче было шесть камней, во второй куче — S камней; 1 ≤ S ≤ 61.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых
                                ходах противника. Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации,
                                которая ему может встретиться при различной игре противника. В описание выигрышной стратегии не
                                следует включать ходы играющего по этой стратегии игрока, не являющиеся для него безусловно выигрышными,
                                то есть не являющиеся выигрышными независимо от игры противника.<br>
                                Известно, что Ваня выиграл своим первым ходом после неудачного первого хода Пети.
                                Укажите минимальное значение S, когда такая ситуация возможна.
                           </p>
                           <form method="POST">
                                <label for="var5_19">Ответ:</label><br>
                                <input type="text" name_19="var5_19"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 20</b> Тип № 20 <a href="/zad_20">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежат две кучи камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в одну из куч (по своему выбору) один камень или увеличить
                                количество камней в куче в три раза. Например, пусть в одной куче 10 камней, а в другой — 7 камней; такую позицию в игре
                                будем обозначать (10, 7). Тогда за один ход можно получить любую из четырёх позиций: (11, 7), (30, 7), (10, 8), (10, 21).
                                Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда суммарное количество камней в кучах
                                становится не менее 68. Победителем считается игрок, сделавший последний ход, то
                                есть первым получивший такую позицию, при которой в кучах будет 68 или больше камней.<br>
                                В начальный момент в первой куче было шесть камней, во второй куче — S камней; 1 ≤ S ≤ 61.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника.
                                Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации, которая ему может
                                встретиться при различной игре противника. В описание выигрышной стратегии не следует включать ходы
                                играющего по этой стратегии игрока, не являющиеся для него безусловно выигрышными, то есть
                                не являющиеся выигрышными независимо от игры противника.<br>
                                Найдите два таких значения S, при которых у Пети есть выигрышная стратегия, причём одновременно выполняются два условия:<br>
                                — Петя не может выиграть за один ход;<br>
                                — Петя может выиграть своим вторым ходом независимо от того, как будет ходить Ваня.<br>
                                Найденные значения запишите в ответе в порядке возрастания без разделительных знаков.
                           </p>
                           <form method="POST">
                                <label for="var5_20">Ответ:</label><br>
                                <input type="text" name_20="var5_20"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 21</b> Тип № 21 <a href="/zad_21">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежат две кучи камней. Игроки ходят по очереди, первый ход
                                делает Петя. За один ход игрок может добавить в одну из куч (по своему выбору) один камень или увеличить количество камней
                                в куче в три раза. Например, пусть в одной куче 10 камней, а в другой — 7 камней; такую позицию в игре будем обозначать (10, 7).
                                Тогда за один ход можно получить любую из четырёх позиций: (11, 7), (30, 7), (10, 8), (10, 21). Для того чтобы делать ходы,
                                у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда суммарное количество камней в кучах становится не менее 68.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший такую позицию,
                                при которой в кучах будет 68 или больше камней.<br>
                                В начальный момент в первой куче было шесть камней, во второй куче — S камней; 1 ≤ S ≤ 61.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника.
                                писать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации, которая ему может
                                встретиться при различной игре противника. В описание выигрышной стратегии не следует включать ходы
                                играющего по этой стратегии игрока, не являющиеся для него безусловно выигрышными, то есть не
                                являющиеся выигрышными независимо от игры противника.<br>
                                Найдите минимальное значение S, при котором одновременно выполняются два условия:<br>
                                — у Вани есть выигрышная стратегия, позволяющая ему выиграть первым или вторым ходом при любой игре Пети;<br>
                                — у Вани нет стратегии, которая позволит ему гарантированно выиграть первым ходом.
                           </p>
                           <form method="POST">
                                <label for="var5_21">Ответ:</label><br>
                                <input type="text" name_21="var5_21"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 22</b> Тип № 22 <a href="/zad_22">Прототипы</a><br>
                                В файле 22_14.xlsx содержится информация о совокупности N вычислительных процессов, которые могут выполняться параллельно
                                или последовательно. Будем говорить, что процесс B зависит от процесса A, если для выполнения процесса B необходимы результаты
                                выполнения процесса A. В этом случае процессы могут выполняться только последовательно.<br>
                                Информация о процессах представлена в файле в виде таблицы. В первой строке таблицы указан идентификатор процесса (ID),
                                во второй строке таблицы — время его выполнения в миллисекундах, в третьей строке перечислены с разделителем «;» ID процессов,
                                от которых зависит данный процесс. Если процесс является независимым, то в таблице указано значение 0.<br>
                                Определите минимальное время, через которое завершится выполнение всей совокупности процессов, при условии,
                                что все независимые друг от друга процессы могут выполняться параллельно.<br>
                                Типовой пример организации данных в файле:<br><br>
                                <img src="{{ url_for('static', filename='var2_22.png') }}" alt="Схема дорог" style="max-width: 650px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br><br>
                                В данном случае независимые процессы 1 и 2 могут выполняться параллельно, при этом процесс 1 завершится через 4 мс, а процесс 2 — через
                                3 мс с момента старта. Процесс 3 может начаться только после завершения обоих процессов 1 и 2, то есть через 4 мс после старта.
                                Он длится 1 мс и закончится через 4 + 1 = 5 мс после старта. Выполнение процесса 4 может начаться только после завершения
                                процесса 3, то есть через 5 мс. Он длится 7 мс, так что минимальное время завершения всех процессов равно 5 + 7 = 12 мс.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=116482" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var5_22">Ответ:</label><br>
                                <input type="text" name_22="var5_22"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 23</b> Тип № 23 <a href="/zad_23">Прототипы</a><br>
                                Исполнитель преобразует число на экране.<br>
                                У исполнителя есть две команды, которым присвоены номера.<br>
                                1. Прибавить 1.<br>
                                2. Умножить на 2.<br>
                                Первая команда увеличивает число на экране на 1, вторая умножает его на 2. Программа для исполнителя — это последовательность команд.<br>
                                Сколько существует программ, для которых при исходном числе 2 результатом является число 29 и при этом траектория вычислений содержит число 14?<br>
                                Траектория вычислений программы — это последовательность результатов выполнения всех команд программы. Например, для программы 121 при исходном
                                числе 7 траектория будет состоять из чисел 8, 16, 17.
                           </p>

                           <form method="POST">
                                <label for="var5_23">Ответ:</label><br>
                                <input type="text" name_23="var5_23"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 24</b> Тип № 24 <a href="/zad_24">Прототипы</a><br>
                                Текстовый файл состоит не более чем из 106 символов L, D и R. Определите максимальную длину цепочки вида LDRLDRLDR...
                                (составленной из фрагментов LDR, последний фрагмент может быть неполным).<br>
                                Для выполнения этого задания следует написать программу. Ниже приведён файл, который необходимо обработать с помощью данного алгоритма.
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie24/zadanie24_2.txt" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>

                           <form method="POST">
                                <label for="var5_24">Ответ:</label><br>
                                <input type="text" name_24="var5_24"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 25</b> Тип № 25 <a href="/zad_25">Прототипы</a><br>
                                Маска числа — это последовательность цифр, в которой могут встречаться специальные символы «?» и «*». Символ «?» означает ровно
                                одну произвольную цифру, символ «*» означает произвольную (в том числе пустую) последовательность цифр.<br>
                                <i>Пример</i>. Маске 123*4?5 соответствуют числа 123 405 и 12 376 415.<br>
                                Найдите все натуральные числа, не превышающие 1010, которые соответствуют маске 1?493*41 и при этом без остатка делятся
                                на 2023. В ответе запишите все найденные числа в порядке возрастания.          
                           </p>

                           <form method="POST">
                                <label for="var5_25">Ответ:</label><br>
                                <input type="text" name_25="var5_25" style="width: 100px;">
                                <input type="text" name_25_2="var5_25_2" style="width: 100px;">
                                <input type="text" name_25_3="var5_25_3" style="width: 100px;">
                                <input type="text" name_25_4="var5_25_4" style="width: 100px;">
                           </form>
                           <hr>    

                           <p>
                               <b>Задание 26</b> Тип № 26 <a href="/zad_26">Прототипы</a><br>
                                Системный администратор раз в неделю создаёт архив пользовательских файлов. Однако объём диска, куда он помещает архив,
                                может быть меньше, чем суммарный объём архивируемых файлов. Известно, какой объём занимает файл каждого пользователя.<br>
                                По заданной информации об объёме файлов пользователей и свободном объёме на архивном диске определите максимальное число
                                пользователей, чьи файлы можно сохранить в архиве, а также максимальный размер имеющегося файла, который может быть сохранён
                                в архиве, при условии, что сохранены файлы максимально возможного числа пользователей.<br>
                                <b>Входные данные.</b><br>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=71202" style="text-align:center; display:block;" download>Загрузить</a>
                                В первой строке входного файла находятся два числа: S — размер свободного места на диске (натуральное число, не превышающее 10000) и N —
                                количество пользователей (натуральное число, не превышающее 5000). В следующих N строках находятся значения объёмов файлов каждого
                                пользователя (все числа натуральные, не превышающие 100), каждое в отдельной строке.<br>
                                Запишите в ответе два числа: сначала наибольшее число пользователей, чьи файлы могут быть помещены в архив, затем максимальный размер
                                имеющегося файла, который может быть сохранён в архиве, при условии, что сохранены файлы максимально возможного числа пользователей.<br>
                                <i>Пример входного файла:</i><br>
                                100 4<br>
                                80<br>
                                30<br>
                                50<br>
                                40<br>
                                При таких исходных данных можно сохранить файлы максимум двух пользователей.
                                Возможные объёмы этих двух файлов — 30 и 40, 30 и 50 или 40 и 50.
                                Наибольший объём файла из перечисленных пар — 50, поэтому ответ для приведённого примера:<br>
                                2 50
                           </p>

                           <form method="POST">
                                <label for="var5_26">Ответ:</label><br>
                                <input type="text" name_26="var5_26" style="width: 100px;">
                                <input type="text" name_26_2="var5_26_2" style="width: 100px;">
                           </form>
                           <hr>

                           <p>
                               <b>Задание 27</b> Тип № 27 <a href="/zad_27">Прототипы</a><br>
                                Набор данных состоит из троек натуральных чисел. Необходимо распределить все числа на три группы, при этом в каждую группу
                                должно попасть ровно одно число из каждой исходной тройки. Сумма всех чисел в первой группе должна быть чётной, во второй — нечётной.
                                Определите минимально возможную сумму всех чисел в третьей группе.<br>
                                <b>Входные данные.</b>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=78278" style="text-align:center; display:block;" download>Файл A</a>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=78279" style="text-align:center; display:block;" download>Файл B</a>
                                Первая строка входного файла содержит число N — общее количество троек в наборе.
                                Каждая из следующих N строк содержит три натуральных числа, не превышающих 10000.<br>
                                <i>Пример организации исходных данных во входном файле:</i><br>
                                3<br>
                                1 2 3<br>
                                8 12 4<br>
                                6 9 7<br>
                                Для указанных данных искомая сумма равна 11, она соответствует такому
                                распределению чисел по группам: (2, 8, 7), (3, 12, 9), (1, 4, 6).<br>
                                Вам даны два входных файла (A и B), каждый из которых имеет описанную выше структуру.
                                В ответе укажите два числа: сначала значение искомой суммы для файла A, затем для файла B.
                           </p>

                           <form method="POST">
                                <label for="var5_27">Ответ:</label><br>
                                <input type="text" name_27="var5_27" style="width: 100px;">
                                <input type="text" name_27_2="var5_27_2" style="width: 100px;">
                           </form>
                           <hr>

                           <div id="outer">
                                <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="На главную"/>
                           </div>

                       </div>
                   </div>
               </body>
               </html>
            '''
    return render_template_string(html_content)


@app.route('/var_6')
def var_6():
    html_content = '''
               <!DOCTYPE html>
               <html lang="ru">
               <head>
                   <meta charset="UTF-8">
                   <meta name="viewport" content="width=device-width, initial-scale=1.0">
                   <meta name="description" content="ЕГЭ. Вариант 6">
                   <title>ЕГЭ. Вариант 6</title>
                   <link rel="stylesheet" href="2.css">

                   <style>
                   body {
                       font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                       margin: 0;
                       padding: 0;
                       color: #444;
                       background: #f4f4f9;
                       line-height: 1.6;
                   }


                   header {
                       background: linear-gradient(#314455, #5085A5);
                       color: #fff;
                       text-align: center;
                       padding: 2rem 0;
                       box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                   }

                   header h1 {
                       margin: 0;
                       font-size: 2.5rem;
                       letter-spacing: 1px;
                   }


                   header p {
                       font-size: 1.2rem;
                       margin-top: 0.5rem;
                   }

                   nav {
                       text-align: center;
                       padding: 0.7rem 0;
                       position: sticky;
                       top: 0;
                       z-index: 1000;
                   }

                   nav a {
                       color: #000000;
                       text-decoration: none;
                       margin: 0 1rem;
                       font-size: 1.1rem;
                       transition: color 0.3s ease;
                   }

                   nav a:hover {
                       color: #DAA520;
                   }



                   .attraction {
                       background: #fff;
                       border-radius: 8px;
                       margin-bottom: 2rem;
                       overflow: hidden;
                       box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                       transition: transform 0.3s ease, box-shadow 0.3s ease;

                   }


                   .attraction h2 {
                       margin: 1rem 0 0.5rem;
                       font-size: 1.8rem;
                       color: #333;
                       text-align: center;
                   }

                   .attraction p {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 50px;

                   }

                   .attraction form {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 37px;

                   }


                   #outer
                   {
                       width:100%;
                       text-align: center;
                   }

                   .text-for-jobtype {
                     display: none;
                   }

                   #jt-webapp:checked~#t-webapp {
                     display: block;
                   }


               </style>
               </head>
               <body>
                   <header>
                       <h1>Вариант 6</h1>
                       <p>ЕГЭ. Информатика</p>
                   </header>

                   <div class="container">
                       <div class="attraction" id="var6">
                            <p>
                               <b>Задание 1</b> Тип № 1 <a href="/zad_1">Прототипы</a><br>
                               На рисунке справа схема дорог Н-ского района изображена в виде графа, в таблице содержатся сведения о длинах этих дорог (в километрах).<br><br>
                               <img src="{{ url_for('static', filename='var6_1.png') }}" alt="Схема дорог" style="max-width: 600px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Так как таблицу и схему рисовали независимо друг от друга, то нумерация населённых пунктов в таблице никак не связана с буквенными
                               обозначениями на графе. Определите, какова длина дороги из пункта В в пункт Е. В ответе запишите целое число — так, как оно указано в таблице.
                            </p>
                            <form method="POST">
                                <label for="var6_1">Ответ:</label><br>
                                <input type="text" name_1="var6_1"><br>
                            </form>
                            <hr>

                            <p>
                               <b>Задание 2</b> Тип № 2 <a href="/zad_2">Прототипы</a><br>
                                Логическая функция F задаётся выражением (x ∧ ¬y) ∨ (y ≡ z) ∨ ¬w.<br>
                                Дан частично заполненный фрагмент, содержащий неповторяющиеся строки таблицы истинности функции F.<br>
                                Определите, какому столбцу таблицы истинности соответствует каждая из переменных x, y, z, w.<br><br>
                               <img src="{{ url_for('static', filename='var6_2.png') }}" alt="Схема дорог" style="max-width: 620px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               В ответе напишите буквы x, y, z, w в том порядке, в котором идут соответствующие им столбцы (сначала — буква,
                               соответствующая первому столбцу; затем — буква, соответствующая второму столбцу, и т.д.). Буквы в ответе пишите подряд,
                               никаких разделителей между буквами ставить не нужно.
                           </p>
                           <form method="POST">
                                <label for="var6_2">Ответ:</label><br>
                                <input type="text" name_2="var6_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 3</b> Тип № 3 <a href="/zad_3">Прототипы</a><br>
                               В файле приведён фрагмент базы данных «Продукты» о поставках товаров в магазины районов города. База данных состоит из трёх таблиц.
                               <a href="https://inf-ege.sdamgia.ru/get_file?id=94972" style="text-align:center; display:block;" download>Загрузить</a>
                               Таблица «Движение товаров» содержит записи о поставках товаров в магазины города в первой декаде июня 2021 г. и о продаже
                               товаров в этот же период. Таблица «Товар» содержит данные о товарах. Таблица «Магазин» содержит адреса магазинов.<br>
                                На рисунке приведена схема базы данных, содержащая все поля каждой таблицы и связи между ними.<br>
                               <img src="{{ url_for('static', filename='var6_3.png') }}" alt="Схема дорог" style="max-width: 800px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Используя информацию из приведённой базы данных, определите общую стоимость продуктов, поставленных за указанный период
                               с мелькомбината в магазины Заречного района.<br>
                                В ответе запишите целое число — найденную общую стоимость в рублях.
                           </p>

                           <form method="POST">
                                <label for="var6_3">Ответ:</label><br>
                                <input type="text" name_3="var6_3"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 4</b> Тип № 4 <a href="/zad_4">Прототипы</a><br>
                               Все заглавные буквы русского алфавита закодированы неравномерным двоичным кодом, в котором никакое кодовое слово не является
                               началом другого кодового слова. Это условие обеспечивает возможность однозначной расшифровки закодированных сообщений.<br>
                               Известны кодовые слова некоторых букв: А — 00, М — 0100, Д — 101, Х — 11. Известно также, что код слова ЛИЛИЯ содержит 17
                               двоичных знаков. Сколько двоичных знаков содержит код слова МИЛЯ?
                           </p>

                           <form method="POST">
                                <label for="var6_4">Ответ:</label><br>
                                <input type="text" name_4="var6_4"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 5</b> Тип № 5 <a href="/zad_5">Прототипы</a><br>
                                Автомат получает на вход трёхзначное число. По этому числу строится новое число по следующим правилам.<br>
                                1. Складываются первая и вторая, а также вторая и третья цифры исходного числа.<br>
                                2. Полученные два числа записываются друг за другом в порядке убывания (без разделителей).<br>
                                Пример. Исходное число: 348. Суммы: 3 + 4 = 7; 4 + 8 = 12. Результат: 127.<br>
                                Укажите наименьшее число, в результате обработки которого автомат выдаст число 1711.

                           </p>

                           <form method="POST">
                                <label for="var6_5">Ответ:</label><br>
                                <input type="text" name_5="var6_5"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 6</b> Тип № 6 <a href="/zad_6">Прототипы</a><br>
                               Исполнитель Черепаха действует на плоскости с декартовой системой координат. В начальный момент Черепаха находится в
                               начале координат, её голова направлена вдоль положительного направления оси ординат, хвост опущен. При опущенном хвосте
                               Черепаха оставляет на поле след в виде линии. В каждый конкретный момент известно положение исполнителя и направление его движения.
                               У исполнителя существует две команды: Вперёд n (где n — целое число), вызывающая передвижение Черепахи на n единиц в том
                               направлении, куда указывает её голова, и Направо m (где m — целое число), вызывающая изменение направления движения на
                               m градусов по часовой стрелке. Запись <b>Повтори k [Команда1 Команда2 … КомандаS]</b> означает, что последовательность из S
                               команд повторится k раз. Черепахе был дан для исполнения следующий алгоритм: <b>Повтори 4 [Вперёд 5 Направо 90 Вперёд 7 Направо 90]</b>.<br>
                               Определите количество точек с целочисленными координатами, лежащих внутри и на границе области, которую ограничивает заданная алгоритмом линия.

                           </p>
                           <form method="POST">
                                <label for="var6_6">Ответ:</label><br>
                                <input type="text" name_6="var6_6"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 7</b> Тип № 7 <a href="/zad_7">Прототипы</a><br>
                               Книгу объёмом 2 Мбайт записали как аудиокнигу. Запись велась в формате стерео (2 канала) с частотой 36 кГц и разрешением 24 бит.
                               За одну минуту записывалось в среднем 1,5 Кбайт текста. Записанный аудиофайл сжали и разделили на 270 фрагментов со средним размером
                               20 Мбайт. Определите, на сколько процентов уменьшился размер файла при сжатии. Заголовки и другую служебную информацию не
                               учитывать. В ответе запишите число – округлённый до целого процент сжатия.
                           </p>
                           <form method="POST">
                                <label for="var6_7">Ответ:</label><br>
                                <input type="text" name_7="var6_7"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 8</b> Тип № 8 <a href="/zad_8">Прототипы</a><br>
                               Все 5-буквенные слова, составленные из букв А, О, У, записаны в алфавитном порядке. Вот начало списка:<br>
                                1. ААААА<br>
                                2. ААААО<br>
                                3. ААААУ<br>
                                4. АААОА<br>
                                ...<br>
                                Укажите номер слова УАУАУ.
                           </p>
                           <form method="POST">
                                <label for="var6_8">Ответ:</label><br>
                                <input type="text" name_8="var6_8"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 9</b> Тип № 9 <a href="/zad_9">Прототипы</a><br>
                                В каждой строке электронной таблицы записаны шесть натуральных чисел.<br>
                                Определите, сколько в таблице строк, для которых выполнены следующие условия:<br>
                                — в строке есть как повторяющиеся, так и неповторяющиеся числа;<br>
                                — среднее арифметическое всех неповторяющихся чисел строки больше, чем среднее арифметическое всех повторяющихся чисел этой строки.<br>
                                При вычислении средних значений каждое число учитывается столько раз, сколько оно встречается в строке.<br>
                                В ответе запишите число — количество строк, для которых выполнены эти условия.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=130227" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var6_9">Ответ:</label><br>
                                <input type="text" name_9="var6_9"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 10</b> Тип № 10 <a href="/zad_10">Прототипы</a><br>
                                Определите, сколько раз в тексте произведения А.С.Пушкина «Капитанская дочка» встречается слово «дочка» или «Дочка».
                                Другие формы этого слова («дочку», «дочки» и т.д.) учитывать не надо.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=76804" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var6_10">Ответ:</label><br>
                                <input type="text" name_10="var6_10"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 11</b> Тип № 11 <a href="/zad_11">Прототипы</a><br>
                               При регистрации в компьютерной системе каждому пользователю выдаётся идентификатор, состоящий из 10 символов, первый и
                               последний из которых — одна из 18 букв, а остальные — цифры (допускается использование 10 десятичных цифр). Каждый такой
                               идентификатор в компьютерной программе записывается минимально возможным и одинаковым целым количеством байт (при этом
                               используют посимвольное кодирование; все цифры кодируются одинаковым и минимально возможным количеством бит, все буквы
                               также кодируются одинаковым и минимально возможным количеством бит).<br>
                                Определите объём памяти, отводимый этой программой для записи 25 идентификаторов. (Ответ дайте в байтах.)
                           </p>
                           <form method="POST">
                                <label for="var6_11">Ответ:</label><br>
                                <input type="text" name_11="var6_11"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 12</b> Тип № 12 <a href="/zad_12">Прототипы</a><br>
                                Исполнитель Редактор получает на вход строку цифр и преобразует её.<br>
                                Редактор может выполнять две команды, в обеих командах v и w обозначают цепочки цифр.<br>
                                А) заменить (v, w<).<br>
                                Эта команда заменяет в строке первое слева вхождение цепочки v на цепочку w. Например, выполнение команды<br>
                                заменить (111, 27) преобразует строку 05111150 в строку 0527150.<br>
                                Если в строке нет вхождений цепочки v, то выполнение команды заменить (v, w) не меняет эту строку.<br>
                                Б) нашлось (v).<br>
                                Эта команда проверяет, встречается ли цепочка v в строке исполнителя Редактор.
                                Если она встречается, то команда возвращает логическое значение «истина», в противном случае возвращает значение «ложь».
                                Строка исполнителя при этом не изменяется.<br>
                                Какая строка получится в результате применения приведённой ниже программы к строке, состоящей из 85 идущих подряд цифр 7?
                                В ответе запишите полученную строку.<br>
                                НАЧАЛО<br>
                                ПОКА нашлось (333) ИЛИ нашлось (777)<br>
                                ЕСЛИ нашлось (333)<br>
                                ТО заменить (333, 7)<br>
                                ИНАЧЕ заменить (777, 3)<br>
                                КОНЕЦ ЕСЛИ<br>
                                КОНЕЦ ПОКА<br>
                                КОНЕЦ

                           </p>
                           <form method="POST">
                                <label for="var6_12">Ответ:</label><br>
                                <input type="text" name_12="var6_12"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 13</b> Тип № 13 <a href="/zad_13">Прототипы</a><br>
                                В терминологии сетей TCP/IP маской сети называется двоичное число, определяющее, какая часть IP-адреса узла сети
                                относится к адресу сети, а какая — к адресу самого узла в этой сети. Обычно маска записывается по тем же правилам,
                                что и IP-адрес, — в виде четырёх байтов, причём каждый байт записывается в виде десятичного числа. При этом в маске сначала
                                (в старших разрядах) стоят единицы, а затем с некоторого разряда — нули. Адрес сети получается в результате применения
                                поразрядной конъюнкции к заданным IP-адресу узла и маске.<br>
                                Например, если IP-адрес узла равен 231.32.255.131, а маска равна 255.255.240.0, то адрес сети равен 231.32.240.0.<br>
                                Для узла с IP-адресом 119.83.208.27 адрес сети равен 119.83.192.0. Каково наименьшее возможное количество единиц в разрядах маски?
                           </p>
                           <form method="POST">
                                <label for="var6_13">Ответ:</label><br>
                                <input type="text" name_13="var6_13"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 14</b> Тип № 14 <a href="/zad_14">Прототипы</a><br>
                                Операнды арифметического выражения записаны в системе счисления с основанием 19:<br><br>
                                <img src="{{ url_for('static', filename='var6_14.png') }}" alt="Схема дорог" style="max-width: 800px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                                В записи чисел переменной х обозначена неизвестная цифра из алфавита 19-ричной системы счисления. Определите наибольшее значение
                                х, при котором значение данного арифметического выражения кратно 18. Для найденного значения х вычислите частное от деления
                                значения арифметического выражения на 18 и укажите его в ответе в десятичной системе счисления. Основание системы
                                счисления указывать не нужно.
                           </p>
                           <form method="POST">
                                <label for="var6_14">Ответ:</label><br>
                                <input type="text" name_14="var6_14"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 15</b> Тип № 15 <a href="/zad_15">Прототипы</a><br>
                                На числовой прямой даны два отрезка: P = [3, 13] и Q = [12, 22]. Какова наибольшая возможная длина интервала A, что формула<br>
                                ((х ∈ A) → (х ∈ Р)) ∨ (х ∈ Q)<br>
                                тождественно истинна, то есть принимает значение 1 при любом значении переменной х.
                           </p>
                           <form method="POST">
                                <label for="var6_15">Ответ:</label><br>
                                <input type="text" name_15="var6_15"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 16</b> Тип № 16 <a href="/zad_16">Прототипы</a><br>
                                Алгоритм вычисления значений функций F(n), где n — натуральное число, задан следующими соотношениями:<br>
                                F(1) = 1;<br>
                                F(2) = 2;<br>
                                F(3) = 3;<br>
                                F(n) = F(n − 3) · n при n > 3.<br>
                                Чему равно значение функции F(11)? В ответе запишите только натуральное число.
                           </p>
                           <form method="POST">
                                <label for="var6_16">Ответ:</label><br>
                                <input type="text" name_16="var6_16"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 17</b> Тип № 17 <a href="/zad_17">Прототипы</a><br>
                                В файле содержится последовательность из 10000 целых положительных чисел. Каждое число не превышает 10000. Определите и
                                запишите в ответе сначала количество пар элементов последовательности, у которых сумма элементов кратна 120, затем
                                максимальную из сумм элементов таких пар. В данной задаче под парой подразумевается два различных элемента последовательности.
                                Порядок элементов в паре не важен.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=91272" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var6_17">Ответ:</label><br>
                                <input type="text" name="var6_17"><br>
                                <input type="text" name_17="var6_17_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 18</b> Тип № 18 <a href="/zad_18">Прототипы</a><br>
                                Квадрат разлинован на N×N клеток (1 < N < 17). Исполнитель Робот может перемещаться по клеткам, выполняя за одно перемещение
                                одну из двух команд: вправо или вниз. По команде вправо Робот перемещается в соседнюю правую клетку, по команде вниз — в соседнюю
                                нижнюю. При попытке выхода за границу квадрата Робот разрушается. Перед каждым запуском Робота в каждой клетке квадрата
                                лежит монета достоинством от 1 до 100. Посетив клетку, Робот забирает монету с собой; это также относится к начальной и
                                конечной клетке маршрута Робота.
                                <a href="https://inf-ege.sdamgia.ru/doc/inf/zadanie18/zadanie18_8.xlsx" style="text-align:center; display:block;" download>Загрузить</a>
                                Откройте файл. Определите максимальную и минимальную денежную сумму, которую может собрать Робот, пройдя из левой верхней
                                клетки в правую нижнюю. В ответ запишите два числа друг за другом без разделительных знаков — сначала
                                максимальную сумму, затем минимальную.<br>
                                Исходные данные представляют собой электронную таблицу размером N×N, каждая ячейка которой соответствует клетке квадрата.<br>
                                <i>Пример входных данных</i>:
                                <img src="{{ url_for('static', filename='var5_18.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                                Для указанных входных данных ответом должна быть пара чисел 41 и 22.
                           </p>
                           <form method="POST">
                                <label for="var5_18">Ответ:</label><br>
                                <input type="text" name_18="var5_18"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 19</b> Тип № 19 <a href="/zad_19">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежат две кучи камней. Игроки ходят по очереди, первый
                                ход делает Петя. За один ход игрок может добавить в одну из куч (по своему выбору) один камень или увеличить количество
                                камней в куче в три раза. Например, пусть в одной куче 7 камней, а в другой — 9 камней; такую позицию мы будем обозначать (7, 9).
                                За один ход из позиции (7, 9) можно получить любую из четырёх позиций: (8, 9), (21, 9), (7, 10), (7, 27). Чтобы делать ходы,
                                у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда суммарное количество камней в кучах
                                становится не менее 45. Победителем считается игрок, сделавший последний ход,
                                то есть первым получивший позицию, в которой в кучах будет 45 или больше камней.<br>
                                В начальный момент в первой куче было 4 камня, во второй куче — S камней; 1 ≤ S ≤ 40.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника.
                                Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации, которая ему
                                может встретиться при различной игре противника. В описание выигрышной стратегии не следует включать
                                ходы играющего по этой стратегии игрока, не являющиеся для него безусловно выигрышными,
                                то есть не являющиеся выигрышными независимо от игры противника.<br>
                                Известно, что Ваня выиграл своим первым ходом после неудачного первого хода Пети.
                                Укажите минимальное значение S, когда такая ситуация возможна
                           </p>
                           <form method="POST">
                                <label for="var6_19">Ответ:</label><br>
                                <input type="text" name_19="var6_19"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 20</b> Тип № 20 <a href="/zad_20">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежат две кучи камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в одну из куч (по своему выбору) один камень или увеличить
                                количество камней в куче в три раза. Например, пусть в одной куче 7 камней, а в другой — 9 камней; такую позицию мы будем
                                обозначать (7, 9). За один ход из позиции (7, 9) можно получить любую из четырёх позиций: (8, 9), (21, 9), (7, 10), (7, 27).
                                Чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда суммарное количество камней в кучах становится не менее 45.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший позицию, в которой в кучах будет 45 или больше камней.<br>
                                В начальный момент в первой куче было 4 камня, во второй куче — S камней; 1 ≤ S ≤ 40.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых
                                ходах противника. Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой
                                ситуации, которая ему может встретиться при различной игре противника.
                                В описание выигрышной стратегии не следует включать ходы играющего по этой стратегии игрока,
                                не являющиеся для него безусловно выигрышными, то есть не являющиеся выигрышными независимо от игры противника.<br>
                                Найдите два таких значения S, при которых у Пети есть выигрышная стратегия, причём одновременно выполняются два условия:<br>
                                — Петя не может выиграть за один ход;<br>
                                — Петя может выиграть своим вторым ходом независимо от того, как будет ходить Ваня.<br>
                                Найденные значения запишите в ответе в порядке возрастания без разделительных знаков.
                           </p>
                           <form method="POST">
                                <label for="var6_20">Ответ:</label><br>
                                <input type="text" name_20="var6_20"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 21</b> Тип № 21 <a href="/zad_21">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежат две кучи камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в одну из куч (по своему выбору) один камень или увеличить
                                количество камней в куче в три раза. Например, пусть в одной куче 7 камней, а в другой — 9 камней; такую позицию мы будем
                                обозначать (7, 9). За один ход из позиции (7, 9) можно получить любую из четырёх позиций: (8, 9), (21, 9), (7, 10), (7, 27).
                                Чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда суммарное количество камней в кучах
                                становится не менее 45. Победителем считается игрок, сделавший последний ход,
                                то есть первым получивший позицию, в которой в кучах будет 45 или больше камней.<br>
                                В начальный момент в первой куче было 4 камня, во второй куче — S камней; 1 ≤ S ≤ 40.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника.
                                Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации, которая ему может встретиться
                                при различной игре противника. В описание выигрышной стратегии не следует включать ходы играющего по этой стратегии игрока,
                                не являющиеся для него безусловно выигрышными, то есть не являющиеся выигрышными независимо от игры противника.<br>
                                Найдите минимальное значение S, при котором одновременно выполняются два условия:<br>
                                — у Вани есть выигрышная стратегия, позволяющая ему выиграть первым или вторым ходом при любой игре Пети;<br>
                                — у Вани нет стратегии, которая позволит ему гарантированно выиграть первым ходом.
                           </p>
                           <form method="POST">
                                <label for="var6_21">Ответ:</label><br>
                                <input type="text" name_21="var6_21"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 22</b> Тип № 22 <a href="/zad_22">Прототипы</a><br>
                                В файле 22_16.xlsx содержится информация о совокупности N вычислительных процессов, которые могут выполняться параллельно или
                                последовательно. Будем говорить, что процесс B зависит от процесса A, если для выполнения процесса B необходимы результаты
                                выполнения процесса A. В этом случае процессы могут выполняться только последовательно.<br>
                                Информация о процессах представлена в файле в виде таблицы. В первой строке таблицы указан идентификатор процесса
                                (ID), во второй строке таблицы — время его выполнения в миллисекундах, в третьей строке перечислены с разделителем «;» ID
                                процессов, от которых зависит данный процесс. Если процесс является независимым, то в таблице указано значение 0.<br>
                                Определите минимальное время, через которое завершится выполнение всей совокупности процессов, при условии,
                                что все независимые друг от друга процессы могут выполняться параллельно.<br>
                                Типовой пример организации данных в файле:<br><br>
                                <img src="{{ url_for('static', filename='var2_22.png') }}" alt="Схема дорог" style="max-width: 650px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br><br>
                                В данном случае независимые процессы 1 и 2 могут выполняться параллельно, при этом процесс 1 завершится через 4 мс, а процесс 2 — через
                                3 мс с момента старта. Процесс 3 может начаться только после завершения обоих процессов 1 и 2, то есть через 4 мс после старта.
                                Он длится 1 мс и закончится через 4 + 1 = 5 мс после старта. Выполнение процесса 4 может начаться только после завершения
                                процесса 3, то есть через 5 мс. Он длится 7 мс, так что минимальное время завершения всех процессов равно 5 + 7 = 12 мс.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=116490" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var6_22">Ответ:</label><br>
                                <input type="text" name_22="var6_22"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 23</b> Тип № 23 <a href="/zad_23">Прототипы</a><br>
                                Исполнитель Вычислитель преобразует число на экране.<br>
                                У исполнителя есть три команды, которым присвоены номера.<br>
                                1. Прибавить 1.<br>
                                2. Умножить на 3.<br>
                                3. Прибавить 2.<br>
                                Первая команда увеличивает число на экране на 1, вторая умножает его на 3, третье увеличивает его на 2.<br>
                                Программа для исполнителя Вычислитель — это последовательность команд.<br>
                                Сколько существует программ, которые преобразуют исходное число 2 в число 12 и при этом траектория вычислений содержит числа 9 и 11?<br>
                                Траектория вычислений программы — это последовательность результатов выполнения всех команд программы.
                                Например, для программы 132 при исходном числе 7 траектория будет состоять из чисел 8, 10, 30.
                           </p>

                           <form method="POST">
                                <label for="var6_23">Ответ:</label><br>
                                <input type="text" name_23="var6_23"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 24</b> Тип № 24 <a href="/zad_24">Прототипы</a><br>
                                Текстовый файл содержит строки различной длины. Общий объём файла не превышает 1 Мбайт. Строки содержат только заглавные
                                буквы латинского алфавита (ABC…Z). Определите количество строк, в которых буква A встречается чаще, чем буква E.<br>
                                Для выполнения этого задания следует написать программу. Ниже приведён файл, который необходимо обработать с помощью данного алгоритма.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=76930" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>

                           <form method="POST">
                                <label for="var6_24">Ответ:</label><br>
                                <input type="text" name_24="var6_24"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 25</b> Тип № 25 <a href="/zad_25">Прототипы</a><br>
                                Рассмотрим произвольное натуральное число, представим его всеми возможными способами в виде произведения двух натуральных чисел
                                и найдём для каждого такого произведения разность сомножителей. Например, для числа 16 получим: 16 = 16*1 = 8*2 = 4*4,
                                множество разностей содержит числа 15, 6 и 0. Найдите все натуральные числа, принадлежащие отрезку [1 000 000; 2 000 000],
                                у которых составленное описанным способом множество разностей будет содержать не меньше трёх элементов, не превышающих 100.
                                В ответе перечислите найденные числа в порядке возрастания.
                           </p>

                           <form method="POST">
                                <label for="var6_25">Ответ:</label><br>
                                <input type="text" name_25="var6_25" style="width: 100px;">
                                <input type="text" name_25_2="var6_25_2" style="width: 100px;"><br>
                                <input type="text" name_25_3="var6_25_3" style="width: 100px;">
                                <input type="text" name_25_4="var6_25_4" style="width: 100px;"><br>
                                <input type="text" name_25_5="var6_25_5" style="width: 100px;">
                                <input type="text" name_25_6="var6_25_6" style="width: 100px;"><br>
                                <input type="text" name_25_7="var6_25_7" style="width: 100px;">
                                <input type="text" name_25_8="var6_25_8" style="width: 100px;"><br>
                                <input type="text" name_25_9="var6_25_9" style="width: 100px;">
                                <input type="text" name_25_10="var6_25_10" style="width: 100px;">
                           </form>
                           <hr>    

                           <p>
                               <b>Задание 26</b> Тип № 26 <a href="/zad_26">Прототипы</a><br>
                                Продавец предоставляет покупателю, делающему большую закупку, скидку по следующим правилам:<br>
                                — на каждый второй товар стоимостью больше 100 рублей предоставляется скидка 30%;<br>
                                — общая стоимость покупки со скидкой округляется вверх до целого числа рублей;<br>
                                — порядок товаров в списке определяет продавец и делает это так, чтобы общая сумма скидки была наименьшей.<br>
                                По известной стоимости каждого товара в покупке необходимо определить общую стоимость покупки с учётом
                                скидки и стоимость самого дорогого товара, на который будет предоставлена скидка.<br>
                                <b>Входные данные.</b><br>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=77428" style="text-align:center; display:block;" download>Загрузить</a>
                                Первая строка входного файла содержит число N — общее количество купленных товаров. Каждая из следующих N строк
                                содержит одно целое число — стоимость товара в рублях.<br>
                                В ответе запишите два целых числа: сначала общую стоимость покупки с учётом скидки, затем стоимость самого дорогого товара,
                                на который будет предоставлена скидка.<br>
                                <i>Пример входного файла:</i><br>
                                6<br>
                                125<br>
                                100<br>
                                490<br>
                                215<br>
                                144<br>
                                320<br>
                                В данном случае товар стоимостью 100 не участвует в определении скидки,
                                остальные товары продавцу выгодно расположить в таком порядке цен: 490, 125, 215, 144, 320.
                                Тогда скидка предоставляется на товары стоимостью 125 и 144. Стоимость этих двух товаров
                                со скидкой составит 188,3 рубля, после округления — 189 рублей. Общая стоимость покупки составит:<br>
                                100 + 490 + 215 + 320 + 189 = 1314 рублей.<br>
                                Самый дорогой товар, на который будет получена скидка, стоит 144 рубля. В ответе нужно записать числа 1314 и 144.
                           </p>

                           <form method="POST">
                                <label for="var6_26">Ответ:</label><br>
                                <input type="text" name_26="var6_26" style="width: 100px;">
                                <input type="text" name_26_2="var6_26_2" style="width: 100px;">
                           </form>
                           <hr>

                           <p>
                               <b>Задание 27</b> Тип № 27 <a href="/zad_27">Прототипы</a><br>
                                Набор данных состоит из нечётного количества пар натуральных чисел. Необходимо выбрать из каждой пары ровно одно число так,
                                чтобы чётность суммы выбранных чисел совпадала с чётностью большинства выбранных чисел и при этом сумма выбранных чисел
                                была как можно меньше. Определите минимальную сумму, которую можно получить при таком выборе. Гарантируется, что удовлетворяющий
                                условиям выбор возможен.<br>
                                <b>Входные данные.</b>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=79118" style="text-align:center; display:block;" download>Файл A</a>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=79119" style="text-align:center; display:block;" download>Файл B</a>
                                Первая строка входного файла содержит число N — общее количество троек в наборе.
                                Каждая из следующих N строк содержит три натуральных числа, не превышающих 10000.<br>
                                <i>Пример организации исходных данных во входном файле:</i><br>
                                5<br>
                                15 8<br>
                                5 11<br>
                                6 3<br>
                                7 2<br>
                                9 14<br>
                                Для указанных данных надо выбрать числа 8, 5, 3, 2 и 9. Большинство из них нечётны,
                                сумма выбранных чисел равна 27 и тоже нечётна. В ответе надо записать число 27.<br>
                                Вам даны два входных файла (A и B), каждый из которых имеет описанную выше структуру.
                                В ответе укажите два числа: сначала значение искомой суммы для файла A, затем для файла B.
                           </p>

                           <form method="POST">
                                <label for="var6_27">Ответ:</label><br>
                                <input type="text" name_27="var6_27" style="width: 100px;">
                                <input type="text" name_27_2="var6_27_2" style="width: 100px;">
                           </form>
                           <hr>

                           <div id="outer">
                                <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="На главную"/>
                           </div>

                       </div>
                   </div>
               </body>
               </html>
            '''
    return render_template_string(html_content)


@app.route('/var_7')
def var_7():
    html_content = '''
               <!DOCTYPE html>
               <html lang="ru">
               <head>
                   <meta charset="UTF-8">
                   <meta name="viewport" content="width=device-width, initial-scale=1.0">
                   <meta name="description" content="ЕГЭ. Вариант 7">
                   <title>ЕГЭ. Вариант 7</title>
                   <link rel="stylesheet" href="2.css">

                   <style>
                   body {
                       font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                       margin: 0;
                       padding: 0;
                       color: #444;
                       background: #f4f4f9;
                       line-height: 1.6;
                   }


                   header {
                       background: linear-gradient(#314455, #5085A5);
                       color: #fff;
                       text-align: center;
                       padding: 2rem 0;
                       box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                   }

                   header h1 {
                       margin: 0;
                       font-size: 2.5rem;
                       letter-spacing: 1px;
                   }


                   header p {
                       font-size: 1.2rem;
                       margin-top: 0.5rem;
                   }

                   nav {
                       text-align: center;
                       padding: 0.7rem 0;
                       position: sticky;
                       top: 0;
                       z-index: 1000;
                   }

                   nav a {
                       color: #000000;
                       text-decoration: none;
                       margin: 0 1rem;
                       font-size: 1.1rem;
                       transition: color 0.3s ease;
                   }

                   nav a:hover {
                       color: #DAA520;
                   }



                   .attraction {
                       background: #fff;
                       border-radius: 8px;
                       margin-bottom: 2rem;
                       overflow: hidden;
                       box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                       transition: transform 0.3s ease, box-shadow 0.3s ease;

                   }


                   .attraction h2 {
                       margin: 1rem 0 0.5rem;
                       font-size: 1.8rem;
                       color: #333;
                       text-align: center;
                   }

                   .attraction p {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 50px;

                   }

                   .attraction form {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 37px;

                   }


                   #outer
                   {
                       width:100%;
                       text-align: center;
                   }

                   .text-for-jobtype {
                     display: none;
                   }

                   #jt-webapp:checked~#t-webapp {
                     display: block;
                   }


               </style>
               </head>
               <body>
                   <header>
                       <h1>Вариант 7</h1>
                       <p>ЕГЭ. Информатика</p>
                   </header>

                   <div class="container">
                       <div class="attraction" id="var7">
                            <p>
                               <b>Задание 1</b> Тип № 1 <a href="/zad_1">Прототипы</a><br>
                               На рисунке схема дорог изображена в виде графа, в таблице содержатся сведения о длине этих дорог в километрах. Так как
                               таблицу и схему рисовали независимо друг от друга, нумерация населённых пунктов в таблице никак не связана с буквенными
                               обозначениями на графе. Определите длину более длинной из дорог ГЖ и ЕИ. В ответе запишите целое число — длину дороги в километрах.<br><br>
                               <img src="{{ url_for('static', filename='var7_1.png') }}" alt="Схема дорог" style="max-width: 600px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                            </p>
                            <form method="POST">
                                <label for="var7_1">Ответ:</label><br>
                                <input type="text" name_1="var7_1"><br>
                            </form>
                            <hr>

                            <p>
                               <b>Задание 2</b> Тип № 2 <a href="/zad_2">Прототипы</a><br>
                                Логическая функция F задаётся выражением ((w → ¬x) ≡ (z → y)) ∧ (y ∨ w).<br>
                                Дан частично заполненный фрагмент, содержащий неповторяющиеся строки таблицы истинности функции F.<br>
                                Определите, какому столбцу таблицы истинности соответствует каждая из переменных x, y, z, w.<br><br>
                               <img src="{{ url_for('static', filename='var7_2.png') }}" alt="Схема дорог" style="max-width: 620px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               В ответе напишите буквы x, y, z, w в том порядке, в котором идут соответствующие им столбцы (сначала буква, соответствующая
                               первому столбцу; затем буква, соответствующая второму столбцу, и т.д.). Буквы в ответе пишите подряд, никаких разделителей
                               между буквами ставить не нужно.
                           </p>
                           <form method="POST">
                                <label for="var7_2">Ответ:</label><br>
                                <input type="text" name_2="var7_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 3</b> Тип № 3 <a href="/zad_3">Прототипы</a><br>
                               В файле приведён фрагмент базы данных «Продукты» о поставках товаров в магазины районов города. База данных состоит из трёх таблиц.
                               <a href="https://inf-ege.sdamgia.ru/get_file?id=98723" style="text-align:center; display:block;" download>Загрузить</a>
                               Таблица «Движение товаров» содержит записи о поставках товаров в магазины города в первой декаде июня 2021 г. и о продаже
                               товаров в этот же период. Таблица «Товар» содержит данные о товарах. Таблица «Магазин» содержит адреса магазинов.<br>
                                На рисунке приведена схема базы данных, содержащая все поля каждой таблицы и связи между ними.<br>
                               <img src="{{ url_for('static', filename='var6_3.png') }}" alt="Схема дорог" style="max-width: 800px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Используя информацию из приведённой базы данных, определите, сколько килограммов кофе всех видов поступило за указанный период
                               в магазины Октябрьского района.<br>
                           </p>

                           <form method="POST">
                                <label for="var7_3">Ответ:</label><br>
                                <input type="text" name_3="var7_3"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 4</b> Тип № 4 <a href="/zad_4">Прототипы</a><br>
                               По каналу связи передаются сообщения, содержащие только четыре буквы: М, О, Р, Е; для передачи используется двоичный код,
                               удовлетворяющий условию Фано. Для букв О, Р, Е используются такие кодовые слова: О — 111, Р — 0, Е — 100.<br>
                                Укажите кратчайшее кодовое слово для буквы М. Если таких кодов несколько, укажите код с наибольшим числовым значением.<br>
                                <b>Примечание.</b> Условие Фано означает, что ни одно кодовое слово не является началом другого кодового слова.
                           </p>

                           <form method="POST">
                                <label for="var7_4">Ответ:</label><br>
                                <input type="text" name_4="var7_4"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 5</b> Тип № 5 <a href="/zad_5">Прототипы</a><br>
                                Автомат обрабатывает натуральное число N по следующему алгоритму:<br>
                                1. Строится двоичная запись числа N без ведущих нулей.<br>
                                2. Если в полученной записи единиц больше, чем нулей, то справа
                                приписывается единица. Если нулей больше или нулей и единиц поровну, справа приписывается ноль.<br>
                                3. Полученное число переводится в десятичную запись и выводится на экран.<br>
                                Пример. Дано число N = 13. Алгоритм работает следующим образом.<br>
                                1. Двоичная запись числа N: 1101.<br>
                                2. В записи больше единиц, справа приписывается единица: 11011.<br>
                                3. На экран выводится десятичное значение полученного числа 27.<br>
                                Какое наименьшее число, превышающее 100, может получиться в результате работы автомата?
                           </p>

                           <form method="POST">
                                <label for="var7_5">Ответ:</label><br>
                                <input type="text" name_5="var7_5"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 6</b> Тип № 6 <a href="/zad_6">Прототипы</a><br>
                               Исполнитель Черепаха действует на плоскости с декартовой системой координат. В начальный момент Черепаха находится в начале
                               координат, её голова направлена вдоль положительного направления оси ординат, хвост опущен. При опущенном хвосте
                               Черепаха оставляет на поле след в виде линии. В каждый конкретный момент известно положение исполнителя и направление
                               его движения. У исполнителя существует две команды: Вперёд n (где n — целое число), вызывающая передвижение Черепахи
                               на n единиц в том направлении, куда указывает её голова, и Направо m (где m — целое число), вызывающая изменение
                               направления движения на m градусов по часовой стрелке. Запись <b>Повтори k [Команда1 Команда2 … КомандаS]</b> означает,
                               что последовательность из S команд повторится k раз. Черепахе был дан для исполнения следующий алгоритм:
                               <b>Повтори 12 [Направо 60 Вперёд 1 Направо 60 Вперёд 1 Направо 270]</b>.<br>
                                Определите, сколько точек с целочисленными координатами будут находиться внутри области, ограниченной линией,
                                заданной данным алгоритмом. Точки на линии учитывать не следует.
                           </p>
                           <form method="POST">
                                <label for="var7_6">Ответ:</label><br>
                                <input type="text" name_6="var7_6"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 7</b> Тип № 7 <a href="/zad_7">Прототипы</a><br>
                               Автоматическая фотокамера производит растровые изображения размером 1024 на 600 пикселей. При этом объём файла с изображением не может
                               превышать 300 Кбайт, упаковка данных не производится. Какое максимальное количество цветов можно использовать в палитре?
                           </p>
                           <form method="POST">
                                <label for="var7_7">Ответ:</label><br>
                                <input type="text" name_7="var7_7"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 8</b> Тип № 8 <a href="/zad_8">Прототипы</a><br>
                               Ольга составляет таблицу кодовых слов для передачи сообщений, каждому сообщению соответствует своё кодовое слово.
                               В качестве кодовых слов Ольга использует 4-буквенные слова, в которых есть только буквы A, B, C, D, X, Y.
                               При этом первая буква кодового слова — это буква X или Y, а далее в кодовом слове буквы X и Y не встречаются.
                               Сколько различных кодовых слов может использовать Ольга?
                           </p>
                           <form method="POST">
                                <label for="var7_8">Ответ:</label><br>
                                <input type="text" name_8="var7_8"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 9</b> Тип № 9 <a href="/zad_9">Прототипы</a><br>
                                В каждой строке электронной таблицы записаны шесть натуральных чисел. Определите количество строк таблицы,
                                содержащих числа, для которых одновременно выполнены все следующие условия:<br>
                                — максимальное число встречается в строке ровно один раз;<br>
                                — хотя бы одно число в строке повторяется более одного раза;<br>
                                — максимальное число в строке превышает среднее арифметическое всех остальных чисел этой строки более чем в три раза.<br>
                                В ответе запишите число — количество строк, для которых выполнены эти условия.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=134770" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_9">Ответ:</label><br>
                                <input type="text" name_9="var7_9"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 10</b> Тип № 10 <a href="/zad_10">Прототипы</a><br>
                                Определите, сколько раз в тексте произведения Н.В.Гоголя «Нос» встречается существительное «шерсть» в любом падеже.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=78926" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_10">Ответ:</label><br>
                                <input type="text" name_10="var7_10"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 11</b> Тип № 11 <a href="/zad_11">Прототипы</a><br>
                               При регистрации в компьютерной системе каждому пользователю выдаётся пароль, состоящий из 20 символов и содержащий только
                               заглавные буквы латинского алфавита — всего 26 возможных символов. В базе данных для хранения сведений о каждом
                               пользователе отведено одинаковое и минимально возможное целое число байтов. При этом используют посимвольное кодирование
                               паролей, все символы кодируют одинаковым и минимально возможным количеством битов. Кроме собственно пароля, для каждого
                               пользователя в системе хранятся дополнительные сведения, для чего выделено целое число байтов; это число одно и то же для
                               всех пользователей. Для хранения сведений о 25 пользователях потребовалось 500 байт. Сколько байтов выделено для хранения
                               дополнительных сведений об одном пользователе? В ответе запишите только целое число — количество байтов.
                           </p>
                           <form method="POST">
                                <label for="var7_11">Ответ:</label><br>
                                <input type="text" name_11="var7_11"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 12</b> Тип № 12 <a href="/zad_12">Прототипы</a><br>
                                Исполнитель Редактор получает на вход строку цифр и преобразует её. Редактор может выполнять две команды,
                                в обеих командах v и w обозначают цепочки цифр.<br>
                                А) заменить (v, w).<br>
                                Эта команда заменяет в строке первое слева вхождение цепочки v на цепочку w.
                                Например, выполнение команды заменить (111, 27) преобразует строку 05111150 в строку 0527150.<br>
                                Если в строке нет вхождений цепочки v, то выполнение команды заменить (v, w) не меняет эту строку.<br>
                                Б) нашлось (v).<br>
                                Эта команда проверяет, встречается ли цепочка v в строке исполнителя Редактор.
                                Если она встречается, то команда возвращает логическое значение «истина», в
                                противном случае возвращает значение «ложь». Строка исполнителя при этом не изменяется.<br>
                                Какая строка получится в результате применения приведённой ниже программы к строке, состоящей из 99 единиц?<br>
                                НАЧАЛО<br>
                                ПОКА нашлось (111)<br>
                                ЕСЛИ нашлось (222)<br>
                                ТО заменить (222, 1)<br>
                                ИНАЧЕ заменить (111, 2)<br>
                                КОНЕЦ ЕСЛИ<br>
                                КОНЕЦ ПОКА<br>
                                КОНЕЦ

                           </p>
                           <form method="POST">
                                <label for="var7_12">Ответ:</label><br>
                                <input type="text" name_12="var7_12"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 13</b> Тип № 13 <a href="/zad_13">Прототипы</a><br>
                                В терминологии сетей TCP/IP маской сети называется двоичное число, определяющее, какая часть IP-адреса узла сети относится к адресу
                                сети, а какая — к адресу самого узла в этой сети. При этом в двоичном представлении маски сначала
                                (в старших разрядах) стоят единицы, а затем с некоторого разряда — нули. Обычно маска записывается по тем же правилам,
                                что и IP-адрес, — в виде четырёх байт, причём каждый байт записывается в виде десятичного числа.
                                Адрес сети получается в результате применения поразрядной конъюнкции к IP-адресу узла и маске.<br>
                                Например, если IP-адрес узла равен 231.32.255.131, а маска равна 255.255.240.0, то адрес сети равен 231.32.240.0.
                                Для узла с IP-адресом 218.159.208.24 адрес сети равен 218.159.192.0. Чему равно наибольшее возможное значение
                                третьего слева байта маски? Ответ запишите в виде десятичного числа.
                           </p>
                           <form method="POST">
                                <label for="var7_13">Ответ:</label><br>
                                <input type="text" name_13="var7_13"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 14</b> Тип № 14 <a href="/zad_14">Прототипы</a><br>
                                Значение выражения 125^5 + 25^9 − 30? записали в системе счисления с основанием 5.<br>
                                Сколько цифр 4 содержится в этой записи?
                           </p>
                           <form method="POST">
                                <label for="var7_14">Ответ:</label><br>
                                <input type="text" name_14="var7_14"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 15</b> Тип № 15 <a href="/zad_15">Прототипы</a><br>
                                Для какого наименьшего целого неотрицательного числа A выражение<br>
                                (x * y < A) ∨ (x < y) ∨ (x ≥ 12)<br>
                                тождественно истинно, то есть принимает значение 1 при любых целых неотрицательных x и y?
                           </p>
                           <form method="POST">
                                <label for="var7_15">Ответ:</label><br>
                                <input type="text" name_15="var7_15"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 16</b> Тип № 16 <a href="/zad_16">Прототипы</a><br>
                                Алгоритм вычисления значения функции F(n), где n — натуральное число, задан следующими соотношениями:<br>
                                F(n) = n + 1 при n ≤ 2;<br>
                                F(n) = F(n − 1) + 3 · F(n − 2) при n > 2.<br>
                                Чему равно значение функции F(4)? В ответе запишите только натуральное число.
                           </p>
                           <form method="POST">
                                <label for="var7_16">Ответ:</label><br>
                                <input type="text" name_16="var7_16"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 17</b> Тип № 17 <a href="/zad_17">Прототипы</a><br>
                                В файле содержится последовательность из 10000 целых положительных чисел. Каждое число не превышает 10000.
                                Определите и запишите в ответе сначала количество пар элементов последовательности, у которых разность элементов
                                кратна 60 и хотя бы один из элементов кратен 15, затем максимальную из разностей элементов таких пар. В данной
                                задаче под парой подразумевается два различных элемента последовательности. Порядок элементов в паре не важен.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=91281" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_17">Ответ:</label><br>
                                <input type="text" name="var7_17"><br>
                                <input type="text" name_17="var7_17_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 18</b> Тип № 18 <a href="/zad_18">Прототипы</a><br>
                                Дана последовательность вещественных чисел. Из неё необходимо выбрать несколько подряд идущих чисел так, чтобы каждое
                                следующее число было меньше предыдущего. Какую максимальную сумму могут иметь выбранные числа?<br>
                                В ответе запишите только целую часть максимально возможной суммы. Исходная последовательность записана в виде одного
                                столбца электронной таблицы.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=76811" style="text-align:center; display:block;" download>Загрузить</a>
                                <i>Пример входных данных</i>:
                                <img src="{{ url_for('static', filename='var7_18.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                                Для указанных входных максимально возможная сумма равна 10,4, в ответе надо записать число 10.
                           </p>
                           <form method="POST">
                                <label for="var7_18">Ответ:</label><br>
                                <input type="text" name_18="var7_18"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 19</b> Тип № 19 <a href="/zad_19">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45 камней.
                                Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче становится не менее 51.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу, в которой
                                будет 51 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 50.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника.
                                Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации, которая ему
                                может встретиться при различной игре противника.<br>
                                Известно, что Ваня выиграл своим первым ходом после неудачного
                                первого хода Пети. Укажите минимальное значение S, когда такая ситуация возможна.
                           </p>
                           <form method="POST">
                                <label for="var7_19">Ответ:</label><br>
                                <input type="text" name_19="var7_19"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 20</b> Тип № 20 <a href="/zad_20">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45
                                камней. Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче становится не менее 51.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу,
                                в которой будет 51 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 50.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах
                                противника. Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации,
                                которая ему может встретиться при различной игре противника.<br>
                                Найдите два таких значения S, при которых у Пети есть выигрышная стратегия,
                                причём одновременно выполняются два условия:<br>
                                — Петя не может выиграть за один ход;<br>
                                — Петя может выиграть своим вторым ходом независимо от того, как будет ходить Ваня.<br>
                                Найденные значения запишите в ответе в порядке возрастания без разделительных знаков.
                           </p>
                           <form method="POST">
                                <label for="var7_20">Ответ:</label><br>
                                <input type="text" name_20="var7_20"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 21</b> Тип № 21 <a href="/zad_21">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45 камней.
                                Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче становится не менее 51.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу,
                                в которой будет 51 или больше камней. В начальный момент в куче было S камней; 1 ≤ S ≤ 50.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при
                                любых ходах противника. Описать стратегию игрока — значит, описать, какой ход он должен
                                сделать в любой ситуации, которая ему может встретиться при различной игре противника.<br>
                                Найдите минимальное значение S, при котором одновременно выполняются два условия:<br>
                                — у Вани есть выигрышная стратегия, позволяющая ему выиграть первым или вторым ходом при любой игре Пети;<br>
                                — у Вани нет стратегии, которая позволит ему гарантированно выиграть первым ходом.
                           </p>
                           <form method="POST">
                                <label for="var7_21">Ответ:</label><br>
                                <input type="text" name_21="var7_21"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 22</b> Тип № 22 <a href="/zad_22">Прототипы</a><br>
                                В файле 22_21.xlsx содержится информация о совокупности N вычислительных процессов, которые могут выполняться
                                параллельно или последовательно. Будем говорить, что процесс B зависит от процесса A, если для выполнения
                                процесса B необходимы результаты выполнения процесса A. В этом случае процессы могут выполняться только последовательно.<br>
                                Информация о процессах представлена в файле в виде таблицы. В первом столбце таблицы указан идентификатор
                                процесса (ID), во втором столбце таблицы — время его выполнения в миллисекундах, в третьем столбце перечислены
                                с разделителем «;» ID процессов, от которых зависит данный процесс. Если процесс является независимым, то в таблице указано значение 0.<br>
                                Определите минимальное время, через которое завершится выполнение всей совокупности процессов,
                                при условии, что все независимые друг от друга процессы могут выполняться параллельно.<br>
                                Типовой пример организации данных в файле:<br><br>
                                <img src="{{ url_for('static', filename='var2_22.png') }}" alt="Схема дорог" style="max-width: 650px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br><br>
                                В данном случае независимые процессы 1 и 2 могут выполняться параллельно, при этом процесс 1 завершится через 4 мс, а процесс 2 — через
                                3 мс с момента старта. Процесс 3 может начаться только после завершения обоих процессов 1 и 2, то есть через 4 мс после старта.
                                Он длится 1 мс и закончится через 4 + 1 = 5 мс после старта. Выполнение процесса 4 может начаться только после завершения
                                процесса 3, то есть через 5 мс. Он длится 7 мс, так что минимальное время завершения всех процессов равно 5 + 7 = 12 мс.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=116505" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_22">Ответ:</label><br>
                                <input type="text" name_22="var7_22"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 23</b> Тип № 23 <a href="/zad_23">Прототипы</a><br>
                                Исполнитель РазДва преобразует число на экране. У исполнителя есть две команды, которым присвоены номера:<br>
                                1. Прибавить 1.<br>
                                2. Умножить на 2.<br>
                                Первая команда увеличивает число на экране на 1, вторая умножает его на 2.<br>
                                Программа для исполнителя РазДва — это последовательность команд.<br>
                                Сколько существует программ, которые преобразуют исходное число 2 в число
                                24 и при этом траектория вычислений содержит ровно одно из чисел 11 и 12?<br>
                                Траектория вычислений — это последовательность результатов выполнения всех команд программы.
                                Например, для программы 212 при исходном числе 4 траектория будет состоять из чисел 8, 9, 18.
                           </p>

                           <form method="POST">
                                <label for="var7_23">Ответ:</label><br>
                                <input type="text" name_23="var7_23"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 24</b> Тип № 24 <a href="/zad_24">Прототипы</a><br>
                                Текстовый файл содержит строки различной длины. Общий объём файла не превышает 1 Мбайт. Строки содержат только
                                заглавные буквы латинского алфавита (ABC…Z).<br>
                                Необходимо найти строку, содержащую наименьшее количество букв G (если таких строк несколько, надо взять
                                ту, которая находится в файле раньше), и определить, какая буква встречается в этой строке чаще всего.
                                Если таких букв несколько, надо взять ту, которая позже стоит в алфавите.<br>
                                Пример. Исходный файл:<br>
                                GIGA<br>
                                GABLAB<br>
                                AGAAA<br>
                                В этом примере в первой строке две буквы G, во второй и третьей — по одной.
                                Берём вторую строку, так как она находится в файле раньше. В этой строке чаще других
                                встречаются буквы A и B (по два раза), выбираем букву B, так как она позже стоит в алфавите.
                                В ответе для этого примера надо записать B.<br>
                                Для выполнения этого задания следует написать программу. Ниже приведён файл,
                                который необходимо обработать с помощью данного алгоритма.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=83826" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>

                           <form method="POST">
                                <label for="var7_24">Ответ:</label><br>
                                <input type="text" name_24="var7_24"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 25</b> Тип № 25 <a href="/zad_25">Прототипы</a><br>
                                Найдите все натуральные числа, принадлежащие отрезку [45 000 000; 50 000 000], у которых ровно пять
                                различных нечётных делителей (количество чётных делителей может быть любым). В ответе перечислите найденные числа в порядке возрастания.
                           </p>

                           <form method="POST">
                                <label for="var7_25">Ответ:</label><br>
                                <input type="text" name_25="var7_25" style="width: 100px;">
                                <input type="text" name_25_2="var7_25_2" style="width: 100px;"><br>
                                <input type="text" name_25_3="var7_25_3" style="width: 100px;">
                                <input type="text" name_25_4="var7_25_4" style="width: 100px;"><br>
                                <input type="text" name_25_5="var7_25_5" style="width: 100px;">
                                <input type="text" name_25_6="var7_25_6" style="width: 100px;"><br>
                                <input type="text" name_25_7="var7_25_7" style="width: 100px;">
                                <input type="text" name_25_8="var7_25_8" style="width: 100px;"><br>
                                <input type="text" name_25_9="var7_25_9" style="width: 100px;">
                                <input type="text" name_25_10="var7_25_10" style="width: 100px;">
                           </form>
                           <hr>    

                           <p>
                               <b>Задание 26</b> Тип № 26 <a href="/zad_26">Прототипы</a><br>
                                В текстовом файле записан набор натуральных чисел, не превышающих 10^9. Гарантируется, что все числа различны.
                                Необходимо определить, сколько в наборе таких пар чётных чисел, что их среднее арифметическое тоже присутствует в
                                файле, и чему равно наибольшее из средних арифметических таких пар.<br>
                                <b>Входные данные.</b><br>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=83828" style="text-align:center; display:block;" download>Загрузить</a>
                                Первая строка входного файла содержит целое число N — общее количество чисел в наборе. Каждая из следующих N строк содержит одно число.<br>
                                В ответе запишите два целых числа: сначала количество пар, затем наибольшее среднее арифметическое.<br>
                                <i>Пример входного файла:</i><br>
                                6<br>
                                3<br>
                                8<br>
                                14<br>
                                11<br>
                                2<br>
                                17 В данном случае есть две подходящие пары: 8 и 14 (среднее арифметическое 11), 14 и 2 (среднее арифметическое 8).
                                В ответе надо записать числа 2 и 11.
                           </p>

                           <form method="POST">
                                <label for="var6_26">Ответ:</label><br>
                                <input type="text" name_26="var7_26" style="width: 100px;">
                                <input type="text" name_26_2="var7_26_2" style="width: 100px;">
                           </form>
                           <hr>

                           <p>
                               <b>Задание 27</b> Тип № 27 <a href="/zad_27">Прототипы</a><br>
                                В текстовом файле записан набор пар натуральных чисел, не превышающих 10000. Необходимо выбрать из набора некоторые
                                пары так, чтобы второе число в каждой выбранной паре было нечётным, сумма бо́льших чисел во всех выбранных парах
                                была чётной, а сумма меньших — нечётной. Какую наибольшую сумму чисел во всех выбранных парах можно при этом получить?<br>
                                <b>Входные данные.</b>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=89423" style="text-align:center; display:block;" download>Файл A</a>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=89424" style="text-align:center; display:block;" download>Файл B</a>
                                Первая строка входного файла содержит целое число N — общее количество пар в наборе. Каждая из следующих N строк содержит пару чисел.<br>
                                <i>Пример входного файла:</i><br>
                                4<br>
                                5 3<br>
                                7 15<br>
                                7 14<br>
                                12 9 В данном случае есть три подходящие пары: (5, 3), (7, 15) и (12, 9). Пара (7, 14) не подходит,
                                так как в ней второе число чётное. Чтобы удовлетворить требования, надо взять пары (5, 3), (7, 15) и (12, 9).
                                Сумма бо́льших чисел в этом случае равна 32, сумма меньших равна 19. Общая сумма равна 51. В ответе надо указать число 51.<br>
                                Вам даны два входных файла (A и B), каждый из которых имеет описанную выше структуру.
                                В ответе укажите два числа: сначала значение искомой суммы для файла A, затем для файла B.
                           </p>

                           <form method="POST">
                                <label for="var7_27">Ответ:</label><br>
                                <input type="text" name_27="var7_27" style="width: 100px;">
                                <input type="text" name_27_2="var7_27_2" style="width: 100px;">
                           </form>
                           <hr>

                           <div id="outer">
                                <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="На главную"/>
                           </div>

                       </div>
                   </div>
               </body>
               </html>
            '''
    return render_template_string(html_content)


@app.route('/var_8')
def var_8():
    html_content = '''
               <!DOCTYPE html>
               <html lang="ru">
               <head>
                   <meta charset="UTF-8">
                   <meta name="viewport" content="width=device-width, initial-scale=1.0">
                   <meta name="description" content="ЕГЭ. Вариант 8">
                   <title>ЕГЭ. Вариант 8</title>
                   <link rel="stylesheet" href="2.css">

                   <style>
                   body {
                       font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                       margin: 0;
                       padding: 0;
                       color: #444;
                       background: #f4f4f9;
                       line-height: 1.6;
                   }


                   header {
                       background: linear-gradient(#314455, #5085A5);
                       color: #fff;
                       text-align: center;
                       padding: 2rem 0;
                       box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                   }

                   header h1 {
                       margin: 0;
                       font-size: 2.5rem;
                       letter-spacing: 1px;
                   }


                   header p {
                       font-size: 1.2rem;
                       margin-top: 0.5rem;
                   }

                   nav {
                       text-align: center;
                       padding: 0.7rem 0;
                       position: sticky;
                       top: 0;
                       z-index: 1000;
                   }

                   nav a {
                       color: #000000;
                       text-decoration: none;
                       margin: 0 1rem;
                       font-size: 1.1rem;
                       transition: color 0.3s ease;
                   }

                   nav a:hover {
                       color: #DAA520;
                   }



                   .attraction {
                       background: #fff;
                       border-radius: 8px;
                       margin-bottom: 2rem;
                       overflow: hidden;
                       box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                       transition: transform 0.3s ease, box-shadow 0.3s ease;

                   }


                   .attraction h2 {
                       margin: 1rem 0 0.5rem;
                       font-size: 1.8rem;
                       color: #333;
                       text-align: center;
                   }

                   .attraction p {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 50px;

                   }

                   .attraction form {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 37px;

                   }


                   #outer
                   {
                       width:100%;
                       text-align: center;
                   }

                   .text-for-jobtype {
                     display: none;
                   }

                   #jt-webapp:checked~#t-webapp {
                     display: block;
                   }


               </style>
               </head>
               <body>
                   <header>
                       <h1>Вариант 8</h1>
                       <p>ЕГЭ. Информатика</p>
                   </header>

                   <div class="container">
                       <div class="attraction" id="var8">
                            <p>
                               <b>Задание 1</b> Тип № 1 <a href="/zad_1">Прототипы</a><br>
                               На рисунке справа схема дорог Н-ского района изображена в виде графа; в таблице слева содержатся сведения о протяжённости каждой из
                               этих дорог (в километрах).<br><br>
                               <img src="{{ url_for('static', filename='var8_1.png') }}" alt="Схема дорог" style="max-width: 600px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Так как таблицу и схему рисовали независимо друг от друга, то нумерация населённых пунктов в таблице никак не связана с буквенными
                               обозначениями на графе. Определите, какова длина дороги из пункта Г в пункт Ж. В ответе запишите целое число — так, как оно указано в таблице.
                            </p>
                            <form method="POST">
                                <label for="var7_1">Ответ:</label><br>
                                <input type="text" name_1="var7_1"><br>
                            </form>
                            <hr>

                            <p>
                               <b>Задание 2</b> Тип № 2 <a href="/zad_2">Прототипы</a><br>
                                Логическая функция F задаётся выражением ((w → ¬x) ≡ (z → y)) ∧ (y ∨ w).<br>
                                Дан частично заполненный фрагмент, содержащий неповторяющиеся строки таблицы истинности функции F.<br>
                                Определите, какому столбцу таблицы истинности соответствует каждая из переменных x, y, z, w.<br><br>
                               <img src="{{ url_for('static', filename='var7_2.png') }}" alt="Схема дорог" style="max-width: 620px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               В ответе напишите буквы x, y, z, w в том порядке, в котором идут соответствующие им столбцы (сначала буква, соответствующая
                               первому столбцу; затем буква, соответствующая второму столбцу, и т.д.). Буквы в ответе пишите подряд, никаких разделителей
                               между буквами ставить не нужно.
                           </p>
                           <form method="POST">
                                <label for="var7_2">Ответ:</label><br>
                                <input type="text" name_2="var7_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 3</b> Тип № 3 <a href="/zad_3">Прототипы</a><br>
                               В файле приведён фрагмент базы данных «Продукты» о поставках товаров в магазины районов города. База данных состоит из трёх таблиц.
                               <a href="https://inf-ege.sdamgia.ru/get_file?id=98723" style="text-align:center; display:block;" download>Загрузить</a>
                               Таблица «Движение товаров» содержит записи о поставках товаров в магазины города в первой декаде июня 2021 г. и о продаже
                               товаров в этот же период. Таблица «Товар» содержит данные о товарах. Таблица «Магазин» содержит адреса магазинов.<br>
                                На рисунке приведена схема базы данных, содержащая все поля каждой таблицы и связи между ними.<br>
                               <img src="{{ url_for('static', filename='var6_3.png') }}" alt="Схема дорог" style="max-width: 800px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Используя информацию из приведённой базы данных, определите, сколько килограммов кофе всех видов поступило за указанный период
                               в магазины Октябрьского района.<br>
                           </p>

                           <form method="POST">
                                <label for="var7_3">Ответ:</label><br>
                                <input type="text" name_3="var7_3"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 4</b> Тип № 4 <a href="/zad_4">Прототипы</a><br>
                               По каналу связи передаются сообщения, содержащие только четыре буквы: М, О, Р, Е; для передачи используется двоичный код,
                               удовлетворяющий условию Фано. Для букв О, Р, Е используются такие кодовые слова: О — 111, Р — 0, Е — 100.<br>
                                Укажите кратчайшее кодовое слово для буквы М. Если таких кодов несколько, укажите код с наибольшим числовым значением.<br>
                                <b>Примечание.</b> Условие Фано означает, что ни одно кодовое слово не является началом другого кодового слова.
                           </p>

                           <form method="POST">
                                <label for="var7_4">Ответ:</label><br>
                                <input type="text" name_4="var7_4"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 5</b> Тип № 5 <a href="/zad_5">Прототипы</a><br>
                                Автомат обрабатывает натуральное число N по следующему алгоритму:<br>
                                1. Строится двоичная запись числа N без ведущих нулей.<br>
                                2. Если в полученной записи единиц больше, чем нулей, то справа
                                приписывается единица. Если нулей больше или нулей и единиц поровну, справа приписывается ноль.<br>
                                3. Полученное число переводится в десятичную запись и выводится на экран.<br>
                                Пример. Дано число N = 13. Алгоритм работает следующим образом.<br>
                                1. Двоичная запись числа N: 1101.<br>
                                2. В записи больше единиц, справа приписывается единица: 11011.<br>
                                3. На экран выводится десятичное значение полученного числа 27.<br>
                                Какое наименьшее число, превышающее 100, может получиться в результате работы автомата?
                           </p>

                           <form method="POST">
                                <label for="var7_5">Ответ:</label><br>
                                <input type="text" name_5="var7_5"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 6</b> Тип № 6 <a href="/zad_6">Прототипы</a><br>
                               Исполнитель Черепаха действует на плоскости с декартовой системой координат. В начальный момент Черепаха находится в начале
                               координат, её голова направлена вдоль положительного направления оси ординат, хвост опущен. При опущенном хвосте
                               Черепаха оставляет на поле след в виде линии. В каждый конкретный момент известно положение исполнителя и направление
                               его движения. У исполнителя существует две команды: Вперёд n (где n — целое число), вызывающая передвижение Черепахи
                               на n единиц в том направлении, куда указывает её голова, и Направо m (где m — целое число), вызывающая изменение
                               направления движения на m градусов по часовой стрелке. Запись <b>Повтори k [Команда1 Команда2 … КомандаS]</b> означает,
                               что последовательность из S команд повторится k раз. Черепахе был дан для исполнения следующий алгоритм:
                               <b>Повтори 12 [Направо 60 Вперёд 1 Направо 60 Вперёд 1 Направо 270]</b>.<br>
                                Определите, сколько точек с целочисленными координатами будут находиться внутри области, ограниченной линией,
                                заданной данным алгоритмом. Точки на линии учитывать не следует.
                           </p>
                           <form method="POST">
                                <label for="var7_6">Ответ:</label><br>
                                <input type="text" name_6="var7_6"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 7</b> Тип № 7 <a href="/zad_7">Прототипы</a><br>
                               Автоматическая фотокамера производит растровые изображения размером 1024 на 600 пикселей. При этом объём файла с изображением не может
                               превышать 300 Кбайт, упаковка данных не производится. Какое максимальное количество цветов можно использовать в палитре?
                           </p>
                           <form method="POST">
                                <label for="var7_7">Ответ:</label><br>
                                <input type="text" name_7="var7_7"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 8</b> Тип № 8 <a href="/zad_8">Прототипы</a><br>
                               Ольга составляет таблицу кодовых слов для передачи сообщений, каждому сообщению соответствует своё кодовое слово.
                               В качестве кодовых слов Ольга использует 4-буквенные слова, в которых есть только буквы A, B, C, D, X, Y.
                               При этом первая буква кодового слова — это буква X или Y, а далее в кодовом слове буквы X и Y не встречаются.
                               Сколько различных кодовых слов может использовать Ольга?
                           </p>
                           <form method="POST">
                                <label for="var7_8">Ответ:</label><br>
                                <input type="text" name_8="var7_8"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 9</b> Тип № 9 <a href="/zad_9">Прототипы</a><br>
                                В каждой строке электронной таблицы записаны шесть натуральных чисел. Определите количество строк таблицы,
                                содержащих числа, для которых одновременно выполнены все следующие условия:<br>
                                — максимальное число встречается в строке ровно один раз;<br>
                                — хотя бы одно число в строке повторяется более одного раза;<br>
                                — максимальное число в строке превышает среднее арифметическое всех остальных чисел этой строки более чем в три раза.<br>
                                В ответе запишите число — количество строк, для которых выполнены эти условия.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=134770" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_9">Ответ:</label><br>
                                <input type="text" name_9="var7_9"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 10</b> Тип № 10 <a href="/zad_10">Прототипы</a><br>
                                Определите, сколько раз в тексте произведения Н.В.Гоголя «Нос» встречается существительное «шерсть» в любом падеже.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=78926" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_10">Ответ:</label><br>
                                <input type="text" name_10="var7_10"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 11</b> Тип № 11 <a href="/zad_11">Прототипы</a><br>
                               При регистрации в компьютерной системе каждому пользователю выдаётся пароль, состоящий из 20 символов и содержащий только
                               заглавные буквы латинского алфавита — всего 26 возможных символов. В базе данных для хранения сведений о каждом
                               пользователе отведено одинаковое и минимально возможное целое число байтов. При этом используют посимвольное кодирование
                               паролей, все символы кодируют одинаковым и минимально возможным количеством битов. Кроме собственно пароля, для каждого
                               пользователя в системе хранятся дополнительные сведения, для чего выделено целое число байтов; это число одно и то же для
                               всех пользователей. Для хранения сведений о 25 пользователях потребовалось 500 байт. Сколько байтов выделено для хранения
                               дополнительных сведений об одном пользователе? В ответе запишите только целое число — количество байтов.
                           </p>
                           <form method="POST">
                                <label for="var7_11">Ответ:</label><br>
                                <input type="text" name_11="var7_11"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 12</b> Тип № 12 <a href="/zad_12">Прототипы</a><br>
                                Исполнитель Редактор получает на вход строку цифр и преобразует её. Редактор может выполнять две команды,
                                в обеих командах v и w обозначают цепочки цифр.<br>
                                А) заменить (v, w).<br>
                                Эта команда заменяет в строке первое слева вхождение цепочки v на цепочку w.
                                Например, выполнение команды заменить (111, 27) преобразует строку 05111150 в строку 0527150.<br>
                                Если в строке нет вхождений цепочки v, то выполнение команды заменить (v, w) не меняет эту строку.<br>
                                Б) нашлось (v).<br>
                                Эта команда проверяет, встречается ли цепочка v в строке исполнителя Редактор.
                                Если она встречается, то команда возвращает логическое значение «истина», в
                                противном случае возвращает значение «ложь». Строка исполнителя при этом не изменяется.<br>
                                Какая строка получится в результате применения приведённой ниже программы к строке, состоящей из 99 единиц?<br>
                                НАЧАЛО<br>
                                ПОКА нашлось (111)<br>
                                ЕСЛИ нашлось (222)<br>
                                ТО заменить (222, 1)<br>
                                ИНАЧЕ заменить (111, 2)<br>
                                КОНЕЦ ЕСЛИ<br>
                                КОНЕЦ ПОКА<br>
                                КОНЕЦ

                           </p>
                           <form method="POST">
                                <label for="var7_12">Ответ:</label><br>
                                <input type="text" name_12="var7_12"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 13</b> Тип № 13 <a href="/zad_13">Прототипы</a><br>
                                В терминологии сетей TCP/IP маской сети называется двоичное число, определяющее, какая часть IP-адреса узла сети относится к адресу
                                сети, а какая — к адресу самого узла в этой сети. При этом в двоичном представлении маски сначала
                                (в старших разрядах) стоят единицы, а затем с некоторого разряда — нули. Обычно маска записывается по тем же правилам,
                                что и IP-адрес, — в виде четырёх байт, причём каждый байт записывается в виде десятичного числа.
                                Адрес сети получается в результате применения поразрядной конъюнкции к IP-адресу узла и маске.<br>
                                Например, если IP-адрес узла равен 231.32.255.131, а маска равна 255.255.240.0, то адрес сети равен 231.32.240.0.
                                Для узла с IP-адресом 218.159.208.24 адрес сети равен 218.159.192.0. Чему равно наибольшее возможное значение
                                третьего слева байта маски? Ответ запишите в виде десятичного числа.
                           </p>
                           <form method="POST">
                                <label for="var7_13">Ответ:</label><br>
                                <input type="text" name_13="var7_13"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 14</b> Тип № 14 <a href="/zad_14">Прототипы</a><br>
                                Значение выражения 125^5 + 25^9 − 30? записали в системе счисления с основанием 5.<br>
                                Сколько цифр 4 содержится в этой записи?
                           </p>
                           <form method="POST">
                                <label for="var7_14">Ответ:</label><br>
                                <input type="text" name_14="var7_14"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 15</b> Тип № 15 <a href="/zad_15">Прототипы</a><br>
                                Для какого наименьшего целого неотрицательного числа A выражение<br>
                                (x * y < A) ∨ (x < y) ∨ (x ≥ 12)<br>
                                тождественно истинно, то есть принимает значение 1 при любых целых неотрицательных x и y?
                           </p>
                           <form method="POST">
                                <label for="var7_15">Ответ:</label><br>
                                <input type="text" name_15="var7_15"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 16</b> Тип № 16 <a href="/zad_16">Прототипы</a><br>
                                Алгоритм вычисления значения функции F(n), где n — натуральное число, задан следующими соотношениями:<br>
                                F(n) = n + 1 при n ≤ 2;<br>
                                F(n) = F(n − 1) + 3 · F(n − 2) при n > 2.<br>
                                Чему равно значение функции F(4)? В ответе запишите только натуральное число.
                           </p>
                           <form method="POST">
                                <label for="var7_16">Ответ:</label><br>
                                <input type="text" name_16="var7_16"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 17</b> Тип № 17 <a href="/zad_17">Прототипы</a><br>
                                В файле содержится последовательность из 10000 целых положительных чисел. Каждое число не превышает 10000.
                                Определите и запишите в ответе сначала количество пар элементов последовательности, у которых разность элементов
                                кратна 60 и хотя бы один из элементов кратен 15, затем максимальную из разностей элементов таких пар. В данной
                                задаче под парой подразумевается два различных элемента последовательности. Порядок элементов в паре не важен.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=91281" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_17">Ответ:</label><br>
                                <input type="text" name="var7_17"><br>
                                <input type="text" name_17="var7_17_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 18</b> Тип № 18 <a href="/zad_18">Прототипы</a><br>
                                Дана последовательность вещественных чисел. Из неё необходимо выбрать несколько подряд идущих чисел так, чтобы каждое
                                следующее число было меньше предыдущего. Какую максимальную сумму могут иметь выбранные числа?<br>
                                В ответе запишите только целую часть максимально возможной суммы. Исходная последовательность записана в виде одного
                                столбца электронной таблицы.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=76811" style="text-align:center; display:block;" download>Загрузить</a>
                                <i>Пример входных данных</i>:
                                <img src="{{ url_for('static', filename='var7_18.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                                Для указанных входных максимально возможная сумма равна 10,4, в ответе надо записать число 10.
                           </p>
                           <form method="POST">
                                <label for="var7_18">Ответ:</label><br>
                                <input type="text" name_18="var7_18"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 19</b> Тип № 19 <a href="/zad_19">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45 камней.
                                Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче становится не менее 51.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу, в которой
                                будет 51 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 50.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника.
                                Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации, которая ему
                                может встретиться при различной игре противника.<br>
                                Известно, что Ваня выиграл своим первым ходом после неудачного
                                первого хода Пети. Укажите минимальное значение S, когда такая ситуация возможна.
                           </p>
                           <form method="POST">
                                <label for="var7_19">Ответ:</label><br>
                                <input type="text" name_19="var7_19"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 20</b> Тип № 20 <a href="/zad_20">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45
                                камней. Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче становится не менее 51.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу,
                                в которой будет 51 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 50.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах
                                противника. Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации,
                                которая ему может встретиться при различной игре противника.<br>
                                Найдите два таких значения S, при которых у Пети есть выигрышная стратегия,
                                причём одновременно выполняются два условия:<br>
                                — Петя не может выиграть за один ход;<br>
                                — Петя может выиграть своим вторым ходом независимо от того, как будет ходить Ваня.<br>
                                Найденные значения запишите в ответе в порядке возрастания без разделительных знаков.
                           </p>
                           <form method="POST">
                                <label for="var7_20">Ответ:</label><br>
                                <input type="text" name_20="var7_20"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 21</b> Тип № 21 <a href="/zad_21">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45 камней.
                                Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче становится не менее 51.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу,
                                в которой будет 51 или больше камней. В начальный момент в куче было S камней; 1 ≤ S ≤ 50.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при
                                любых ходах противника. Описать стратегию игрока — значит, описать, какой ход он должен
                                сделать в любой ситуации, которая ему может встретиться при различной игре противника.<br>
                                Найдите минимальное значение S, при котором одновременно выполняются два условия:<br>
                                — у Вани есть выигрышная стратегия, позволяющая ему выиграть первым или вторым ходом при любой игре Пети;<br>
                                — у Вани нет стратегии, которая позволит ему гарантированно выиграть первым ходом.
                           </p>
                           <form method="POST">
                                <label for="var7_21">Ответ:</label><br>
                                <input type="text" name_21="var7_21"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 22</b> Тип № 22 <a href="/zad_22">Прототипы</a><br>
                                В файле 22_21.xlsx содержится информация о совокупности N вычислительных процессов, которые могут выполняться
                                параллельно или последовательно. Будем говорить, что процесс B зависит от процесса A, если для выполнения
                                процесса B необходимы результаты выполнения процесса A. В этом случае процессы могут выполняться только последовательно.<br>
                                Информация о процессах представлена в файле в виде таблицы. В первом столбце таблицы указан идентификатор
                                процесса (ID), во втором столбце таблицы — время его выполнения в миллисекундах, в третьем столбце перечислены
                                с разделителем «;» ID процессов, от которых зависит данный процесс. Если процесс является независимым, то в таблице указано значение 0.<br>
                                Определите минимальное время, через которое завершится выполнение всей совокупности процессов,
                                при условии, что все независимые друг от друга процессы могут выполняться параллельно.<br>
                                Типовой пример организации данных в файле:<br><br>
                                <img src="{{ url_for('static', filename='var2_22.png') }}" alt="Схема дорог" style="max-width: 650px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br><br>
                                В данном случае независимые процессы 1 и 2 могут выполняться параллельно, при этом процесс 1 завершится через 4 мс, а процесс 2 — через
                                3 мс с момента старта. Процесс 3 может начаться только после завершения обоих процессов 1 и 2, то есть через 4 мс после старта.
                                Он длится 1 мс и закончится через 4 + 1 = 5 мс после старта. Выполнение процесса 4 может начаться только после завершения
                                процесса 3, то есть через 5 мс. Он длится 7 мс, так что минимальное время завершения всех процессов равно 5 + 7 = 12 мс.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=116505" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_22">Ответ:</label><br>
                                <input type="text" name_22="var7_22"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 23</b> Тип № 23 <a href="/zad_23">Прототипы</a><br>
                                Исполнитель РазДва преобразует число на экране. У исполнителя есть две команды, которым присвоены номера:<br>
                                1. Прибавить 1.<br>
                                2. Умножить на 2.<br>
                                Первая команда увеличивает число на экране на 1, вторая умножает его на 2.<br>
                                Программа для исполнителя РазДва — это последовательность команд.<br>
                                Сколько существует программ, которые преобразуют исходное число 2 в число
                                24 и при этом траектория вычислений содержит ровно одно из чисел 11 и 12?<br>
                                Траектория вычислений — это последовательность результатов выполнения всех команд программы.
                                Например, для программы 212 при исходном числе 4 траектория будет состоять из чисел 8, 9, 18.
                           </p>

                           <form method="POST">
                                <label for="var7_23">Ответ:</label><br>
                                <input type="text" name_23="var7_23"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 24</b> Тип № 24 <a href="/zad_24">Прототипы</a><br>
                                Текстовый файл содержит строки различной длины. Общий объём файла не превышает 1 Мбайт. Строки содержат только
                                заглавные буквы латинского алфавита (ABC…Z).<br>
                                Необходимо найти строку, содержащую наименьшее количество букв G (если таких строк несколько, надо взять
                                ту, которая находится в файле раньше), и определить, какая буква встречается в этой строке чаще всего.
                                Если таких букв несколько, надо взять ту, которая позже стоит в алфавите.<br>
                                Пример. Исходный файл:<br>
                                GIGA<br>
                                GABLAB<br>
                                AGAAA<br>
                                В этом примере в первой строке две буквы G, во второй и третьей — по одной.
                                Берём вторую строку, так как она находится в файле раньше. В этой строке чаще других
                                встречаются буквы A и B (по два раза), выбираем букву B, так как она позже стоит в алфавите.
                                В ответе для этого примера надо записать B.<br>
                                Для выполнения этого задания следует написать программу. Ниже приведён файл,
                                который необходимо обработать с помощью данного алгоритма.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=83826" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>

                           <form method="POST">
                                <label for="var7_24">Ответ:</label><br>
                                <input type="text" name_24="var7_24"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 25</b> Тип № 25 <a href="/zad_25">Прототипы</a><br>
                                Найдите все натуральные числа, принадлежащие отрезку [45 000 000; 50 000 000], у которых ровно пять
                                различных нечётных делителей (количество чётных делителей может быть любым). В ответе перечислите найденные числа в порядке возрастания.
                           </p>

                           <form method="POST">
                                <label for="var7_25">Ответ:</label><br>
                                <input type="text" name_25="var7_25" style="width: 100px;">
                                <input type="text" name_25_2="var7_25_2" style="width: 100px;"><br>
                                <input type="text" name_25_3="var7_25_3" style="width: 100px;">
                                <input type="text" name_25_4="var7_25_4" style="width: 100px;"><br>
                                <input type="text" name_25_5="var7_25_5" style="width: 100px;">
                                <input type="text" name_25_6="var7_25_6" style="width: 100px;"><br>
                                <input type="text" name_25_7="var7_25_7" style="width: 100px;">
                                <input type="text" name_25_8="var7_25_8" style="width: 100px;"><br>
                                <input type="text" name_25_9="var7_25_9" style="width: 100px;">
                                <input type="text" name_25_10="var7_25_10" style="width: 100px;">
                           </form>
                           <hr>    

                           <p>
                               <b>Задание 26</b> Тип № 26 <a href="/zad_26">Прототипы</a><br>
                                В текстовом файле записан набор натуральных чисел, не превышающих 10^9. Гарантируется, что все числа различны.
                                Необходимо определить, сколько в наборе таких пар чётных чисел, что их среднее арифметическое тоже присутствует в
                                файле, и чему равно наибольшее из средних арифметических таких пар.<br>
                                <b>Входные данные.</b><br>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=83828" style="text-align:center; display:block;" download>Загрузить</a>
                                Первая строка входного файла содержит целое число N — общее количество чисел в наборе. Каждая из следующих N строк содержит одно число.<br>
                                В ответе запишите два целых числа: сначала количество пар, затем наибольшее среднее арифметическое.<br>
                                <i>Пример входного файла:</i><br>
                                6<br>
                                3<br>
                                8<br>
                                14<br>
                                11<br>
                                2<br>
                                17 В данном случае есть две подходящие пары: 8 и 14 (среднее арифметическое 11), 14 и 2 (среднее арифметическое 8).
                                В ответе надо записать числа 2 и 11.
                           </p>

                           <form method="POST">
                                <label for="var6_26">Ответ:</label><br>
                                <input type="text" name_26="var7_26" style="width: 100px;">
                                <input type="text" name_26_2="var7_26_2" style="width: 100px;">
                           </form>
                           <hr>

                           <p>
                               <b>Задание 27</b> Тип № 27 <a href="/zad_27">Прототипы</a><br>
                                В текстовом файле записан набор пар натуральных чисел, не превышающих 10000. Необходимо выбрать из набора некоторые
                                пары так, чтобы второе число в каждой выбранной паре было нечётным, сумма бо́льших чисел во всех выбранных парах
                                была чётной, а сумма меньших — нечётной. Какую наибольшую сумму чисел во всех выбранных парах можно при этом получить?<br>
                                <b>Входные данные.</b>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=89423" style="text-align:center; display:block;" download>Файл A</a>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=89424" style="text-align:center; display:block;" download>Файл B</a>
                                Первая строка входного файла содержит целое число N — общее количество пар в наборе. Каждая из следующих N строк содержит пару чисел.<br>
                                <i>Пример входного файла:</i><br>
                                4<br>
                                5 3<br>
                                7 15<br>
                                7 14<br>
                                12 9 В данном случае есть три подходящие пары: (5, 3), (7, 15) и (12, 9). Пара (7, 14) не подходит,
                                так как в ней второе число чётное. Чтобы удовлетворить требования, надо взять пары (5, 3), (7, 15) и (12, 9).
                                Сумма бо́льших чисел в этом случае равна 32, сумма меньших равна 19. Общая сумма равна 51. В ответе надо указать число 51.<br>
                                Вам даны два входных файла (A и B), каждый из которых имеет описанную выше структуру.
                                В ответе укажите два числа: сначала значение искомой суммы для файла A, затем для файла B.
                           </p>

                           <form method="POST">
                                <label for="var7_27">Ответ:</label><br>
                                <input type="text" name_27="var7_27" style="width: 100px;">
                                <input type="text" name_27_2="var7_27_2" style="width: 100px;">
                           </form>
                           <hr>

                           <div id="outer">
                                <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="На главную"/>
                           </div>

                       </div>
                   </div>
               </body>
               </html>
            '''
    return render_template_string(html_content)


@app.route('/var_9')
def var_9():
    html_content = '''
               <!DOCTYPE html>
               <html lang="ru">
               <head>
                   <meta charset="UTF-8">
                   <meta name="viewport" content="width=device-width, initial-scale=1.0">
                   <meta name="description" content="ЕГЭ. Вариант 9">
                   <title>ЕГЭ. Вариант 9</title>
                   <link rel="stylesheet" href="2.css">

                   <style>
                   body {
                       font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                       margin: 0;
                       padding: 0;
                       color: #444;
                       background: #f4f4f9;
                       line-height: 1.6;
                   }


                   header {
                       background: linear-gradient(#314455, #5085A5);
                       color: #fff;
                       text-align: center;
                       padding: 2rem 0;
                       box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                   }

                   header h1 {
                       margin: 0;
                       font-size: 2.5rem;
                       letter-spacing: 1px;
                   }


                   header p {
                       font-size: 1.2rem;
                       margin-top: 0.5rem;
                   }

                   nav {
                       text-align: center;
                       padding: 0.7rem 0;
                       position: sticky;
                       top: 0;
                       z-index: 1000;
                   }

                   nav a {
                       color: #000000;
                       text-decoration: none;
                       margin: 0 1rem;
                       font-size: 1.1rem;
                       transition: color 0.3s ease;
                   }

                   nav a:hover {
                       color: #DAA520;
                   }



                   .attraction {
                       background: #fff;
                       border-radius: 8px;
                       margin-bottom: 2rem;
                       overflow: hidden;
                       box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                       transition: transform 0.3s ease, box-shadow 0.3s ease;

                   }


                   .attraction h2 {
                       margin: 1rem 0 0.5rem;
                       font-size: 1.8rem;
                       color: #333;
                       text-align: center;
                   }

                   .attraction p {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 50px;

                   }

                   .attraction form {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 37px;

                   }


                   #outer
                   {
                       width:100%;
                       text-align: center;
                   }

                   .text-for-jobtype {
                     display: none;
                   }

                   #jt-webapp:checked~#t-webapp {
                     display: block;
                   }


               </style>
               </head>
               <body>
                   <header>
                       <h1>Вариант 9</h1>
                       <p>ЕГЭ. Информатика</p>
                   </header>

                   <div class="container">
                       <div class="attraction" id="var9">
                            <p>
                               <b>Задание 1</b> Тип № 1 <a href="/zad_1">Прототипы</a><br>
                               На рисунке справа схема дорог Н-ского района изображена в виде графа; в таблице слева содержатся сведения о протяжённости каждой из
                               этих дорог (в километрах).<br><br>
                               <img src="{{ url_for('static', filename='var2_1.png') }}" alt="Схема дорог" style="max-width: 600px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Так как таблицу и схему рисовали независимо друг от друга, то нумерация населённых пунктов в таблице никак не связана с буквенными
                               обозначениями на графе. Определите, какова длина дороги из пункта Г в пункт Ж. В ответе запишите целое число — так, как оно указано в таблице.
                            </p>
                            <form method="POST">
                                <label for="var7_1">Ответ:</label><br>
                                <input type="text" name_1="var7_1"><br>
                            </form>
                            <hr>

                            <p>
                               <b>Задание 2</b> Тип № 2 <a href="/zad_2">Прототипы</a><br>
                                Логическая функция F задаётся выражением ((w → ¬x) ≡ (z → y)) ∧ (y ∨ w).<br>
                                Дан частично заполненный фрагмент, содержащий неповторяющиеся строки таблицы истинности функции F.<br>
                                Определите, какому столбцу таблицы истинности соответствует каждая из переменных x, y, z, w.<br><br>
                               <img src="{{ url_for('static', filename='var7_2.png') }}" alt="Схема дорог" style="max-width: 620px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               В ответе напишите буквы x, y, z, w в том порядке, в котором идут соответствующие им столбцы (сначала буква, соответствующая
                               первому столбцу; затем буква, соответствующая второму столбцу, и т.д.). Буквы в ответе пишите подряд, никаких разделителей
                               между буквами ставить не нужно.
                           </p>
                           <form method="POST">
                                <label for="var7_2">Ответ:</label><br>
                                <input type="text" name_2="var7_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 3</b> Тип № 3 <a href="/zad_3">Прототипы</a><br>
                               В файле приведён фрагмент базы данных «Продукты» о поставках товаров в магазины районов города. База данных состоит из трёх таблиц.
                               <a href="https://inf-ege.sdamgia.ru/get_file?id=98723" style="text-align:center; display:block;" download>Загрузить</a>
                               Таблица «Движение товаров» содержит записи о поставках товаров в магазины города в первой декаде июня 2021 г. и о продаже
                               товаров в этот же период. Таблица «Товар» содержит данные о товарах. Таблица «Магазин» содержит адреса магазинов.<br>
                                На рисунке приведена схема базы данных, содержащая все поля каждой таблицы и связи между ними.<br>
                               <img src="{{ url_for('static', filename='var6_3.png') }}" alt="Схема дорог" style="max-width: 800px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Используя информацию из приведённой базы данных, определите, сколько килограммов кофе всех видов поступило за указанный период
                               в магазины Октябрьского района.<br>
                           </p>

                           <form method="POST">
                                <label for="var7_3">Ответ:</label><br>
                                <input type="text" name_3="var7_3"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 4</b> Тип № 4 <a href="/zad_4">Прототипы</a><br>
                               По каналу связи передаются сообщения, содержащие только четыре буквы: М, О, Р, Е; для передачи используется двоичный код,
                               удовлетворяющий условию Фано. Для букв О, Р, Е используются такие кодовые слова: О — 111, Р — 0, Е — 100.<br>
                                Укажите кратчайшее кодовое слово для буквы М. Если таких кодов несколько, укажите код с наибольшим числовым значением.<br>
                                <b>Примечание.</b> Условие Фано означает, что ни одно кодовое слово не является началом другого кодового слова.
                           </p>

                           <form method="POST">
                                <label for="var7_4">Ответ:</label><br>
                                <input type="text" name_4="var7_4"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 5</b> Тип № 5 <a href="/zad_5">Прототипы</a><br>
                                Автомат обрабатывает натуральное число N по следующему алгоритму:<br>
                                1. Строится двоичная запись числа N без ведущих нулей.<br>
                                2. Если в полученной записи единиц больше, чем нулей, то справа
                                приписывается единица. Если нулей больше или нулей и единиц поровну, справа приписывается ноль.<br>
                                3. Полученное число переводится в десятичную запись и выводится на экран.<br>
                                Пример. Дано число N = 13. Алгоритм работает следующим образом.<br>
                                1. Двоичная запись числа N: 1101.<br>
                                2. В записи больше единиц, справа приписывается единица: 11011.<br>
                                3. На экран выводится десятичное значение полученного числа 27.<br>
                                Какое наименьшее число, превышающее 100, может получиться в результате работы автомата?
                           </p>

                           <form method="POST">
                                <label for="var7_5">Ответ:</label><br>
                                <input type="text" name_5="var7_5"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 6</b> Тип № 6 <a href="/zad_6">Прототипы</a><br>
                               Исполнитель Черепаха действует на плоскости с декартовой системой координат. В начальный момент Черепаха находится в начале
                               координат, её голова направлена вдоль положительного направления оси ординат, хвост опущен. При опущенном хвосте
                               Черепаха оставляет на поле след в виде линии. В каждый конкретный момент известно положение исполнителя и направление
                               его движения. У исполнителя существует две команды: Вперёд n (где n — целое число), вызывающая передвижение Черепахи
                               на n единиц в том направлении, куда указывает её голова, и Направо m (где m — целое число), вызывающая изменение
                               направления движения на m градусов по часовой стрелке. Запись <b>Повтори k [Команда1 Команда2 … КомандаS]</b> означает,
                               что последовательность из S команд повторится k раз. Черепахе был дан для исполнения следующий алгоритм:
                               <b>Повтори 12 [Направо 60 Вперёд 1 Направо 60 Вперёд 1 Направо 270]</b>.<br>
                                Определите, сколько точек с целочисленными координатами будут находиться внутри области, ограниченной линией,
                                заданной данным алгоритмом. Точки на линии учитывать не следует.
                           </p>
                           <form method="POST">
                                <label for="var7_6">Ответ:</label><br>
                                <input type="text" name_6="var7_6"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 7</b> Тип № 7 <a href="/zad_7">Прототипы</a><br>
                               Автоматическая фотокамера производит растровые изображения размером 1024 на 600 пикселей. При этом объём файла с изображением не может
                               превышать 300 Кбайт, упаковка данных не производится. Какое максимальное количество цветов можно использовать в палитре?
                           </p>
                           <form method="POST">
                                <label for="var7_7">Ответ:</label><br>
                                <input type="text" name_7="var7_7"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 8</b> Тип № 8 <a href="/zad_8">Прототипы</a><br>
                               Ольга составляет таблицу кодовых слов для передачи сообщений, каждому сообщению соответствует своё кодовое слово.
                               В качестве кодовых слов Ольга использует 4-буквенные слова, в которых есть только буквы A, B, C, D, X, Y.
                               При этом первая буква кодового слова — это буква X или Y, а далее в кодовом слове буквы X и Y не встречаются.
                               Сколько различных кодовых слов может использовать Ольга?
                           </p>
                           <form method="POST">
                                <label for="var7_8">Ответ:</label><br>
                                <input type="text" name_8="var7_8"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 9</b> Тип № 9 <a href="/zad_9">Прототипы</a><br>
                                В каждой строке электронной таблицы записаны шесть натуральных чисел. Определите количество строк таблицы,
                                содержащих числа, для которых одновременно выполнены все следующие условия:<br>
                                — максимальное число встречается в строке ровно один раз;<br>
                                — хотя бы одно число в строке повторяется более одного раза;<br>
                                — максимальное число в строке превышает среднее арифметическое всех остальных чисел этой строки более чем в три раза.<br>
                                В ответе запишите число — количество строк, для которых выполнены эти условия.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=134770" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_9">Ответ:</label><br>
                                <input type="text" name_9="var7_9"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 10</b> Тип № 10 <a href="/zad_10">Прототипы</a><br>
                                Определите, сколько раз в тексте произведения Н.В.Гоголя «Нос» встречается существительное «шерсть» в любом падеже.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=78926" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_10">Ответ:</label><br>
                                <input type="text" name_10="var7_10"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 11</b> Тип № 11 <a href="/zad_11">Прототипы</a><br>
                               При регистрации в компьютерной системе каждому пользователю выдаётся пароль, состоящий из 20 символов и содержащий только
                               заглавные буквы латинского алфавита — всего 26 возможных символов. В базе данных для хранения сведений о каждом
                               пользователе отведено одинаковое и минимально возможное целое число байтов. При этом используют посимвольное кодирование
                               паролей, все символы кодируют одинаковым и минимально возможным количеством битов. Кроме собственно пароля, для каждого
                               пользователя в системе хранятся дополнительные сведения, для чего выделено целое число байтов; это число одно и то же для
                               всех пользователей. Для хранения сведений о 25 пользователях потребовалось 500 байт. Сколько байтов выделено для хранения
                               дополнительных сведений об одном пользователе? В ответе запишите только целое число — количество байтов.
                           </p>
                           <form method="POST">
                                <label for="var7_11">Ответ:</label><br>
                                <input type="text" name_11="var7_11"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 12</b> Тип № 12 <a href="/zad_12">Прототипы</a><br>
                                Исполнитель Редактор получает на вход строку цифр и преобразует её. Редактор может выполнять две команды,
                                в обеих командах v и w обозначают цепочки цифр.<br>
                                А) заменить (v, w).<br>
                                Эта команда заменяет в строке первое слева вхождение цепочки v на цепочку w.
                                Например, выполнение команды заменить (111, 27) преобразует строку 05111150 в строку 0527150.<br>
                                Если в строке нет вхождений цепочки v, то выполнение команды заменить (v, w) не меняет эту строку.<br>
                                Б) нашлось (v).<br>
                                Эта команда проверяет, встречается ли цепочка v в строке исполнителя Редактор.
                                Если она встречается, то команда возвращает логическое значение «истина», в
                                противном случае возвращает значение «ложь». Строка исполнителя при этом не изменяется.<br>
                                Какая строка получится в результате применения приведённой ниже программы к строке, состоящей из 99 единиц?<br>
                                НАЧАЛО<br>
                                ПОКА нашлось (111)<br>
                                ЕСЛИ нашлось (222)<br>
                                ТО заменить (222, 1)<br>
                                ИНАЧЕ заменить (111, 2)<br>
                                КОНЕЦ ЕСЛИ<br>
                                КОНЕЦ ПОКА<br>
                                КОНЕЦ

                           </p>
                           <form method="POST">
                                <label for="var7_12">Ответ:</label><br>
                                <input type="text" name_12="var7_12"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 13</b> Тип № 13 <a href="/zad_13">Прототипы</a><br>
                                В терминологии сетей TCP/IP маской сети называется двоичное число, определяющее, какая часть IP-адреса узла сети относится к адресу
                                сети, а какая — к адресу самого узла в этой сети. При этом в двоичном представлении маски сначала
                                (в старших разрядах) стоят единицы, а затем с некоторого разряда — нули. Обычно маска записывается по тем же правилам,
                                что и IP-адрес, — в виде четырёх байт, причём каждый байт записывается в виде десятичного числа.
                                Адрес сети получается в результате применения поразрядной конъюнкции к IP-адресу узла и маске.<br>
                                Например, если IP-адрес узла равен 231.32.255.131, а маска равна 255.255.240.0, то адрес сети равен 231.32.240.0.
                                Для узла с IP-адресом 218.159.208.24 адрес сети равен 218.159.192.0. Чему равно наибольшее возможное значение
                                третьего слева байта маски? Ответ запишите в виде десятичного числа.
                           </p>
                           <form method="POST">
                                <label for="var7_13">Ответ:</label><br>
                                <input type="text" name_13="var7_13"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 14</b> Тип № 14 <a href="/zad_14">Прототипы</a><br>
                                Значение выражения 125^5 + 25^9 − 30? записали в системе счисления с основанием 5.<br>
                                Сколько цифр 4 содержится в этой записи?
                           </p>
                           <form method="POST">
                                <label for="var7_14">Ответ:</label><br>
                                <input type="text" name_14="var7_14"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 15</b> Тип № 15 <a href="/zad_15">Прототипы</a><br>
                                Для какого наименьшего целого неотрицательного числа A выражение<br>
                                (x * y < A) ∨ (x < y) ∨ (x ≥ 12)<br>
                                тождественно истинно, то есть принимает значение 1 при любых целых неотрицательных x и y?
                           </p>
                           <form method="POST">
                                <label for="var7_15">Ответ:</label><br>
                                <input type="text" name_15="var7_15"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 16</b> Тип № 16 <a href="/zad_16">Прототипы</a><br>
                                Алгоритм вычисления значения функции F(n), где n — натуральное число, задан следующими соотношениями:<br>
                                F(n) = n + 1 при n ≤ 2;<br>
                                F(n) = F(n − 1) + 3 · F(n − 2) при n > 2.<br>
                                Чему равно значение функции F(4)? В ответе запишите только натуральное число.
                           </p>
                           <form method="POST">
                                <label for="var7_16">Ответ:</label><br>
                                <input type="text" name_16="var7_16"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 17</b> Тип № 17 <a href="/zad_17">Прототипы</a><br>
                                В файле содержится последовательность из 10000 целых положительных чисел. Каждое число не превышает 10000.
                                Определите и запишите в ответе сначала количество пар элементов последовательности, у которых разность элементов
                                кратна 60 и хотя бы один из элементов кратен 15, затем максимальную из разностей элементов таких пар. В данной
                                задаче под парой подразумевается два различных элемента последовательности. Порядок элементов в паре не важен.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=91281" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_17">Ответ:</label><br>
                                <input type="text" name="var7_17"><br>
                                <input type="text" name_17="var7_17_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 18</b> Тип № 18 <a href="/zad_18">Прототипы</a><br>
                                Дана последовательность вещественных чисел. Из неё необходимо выбрать несколько подряд идущих чисел так, чтобы каждое
                                следующее число было меньше предыдущего. Какую максимальную сумму могут иметь выбранные числа?<br>
                                В ответе запишите только целую часть максимально возможной суммы. Исходная последовательность записана в виде одного
                                столбца электронной таблицы.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=76811" style="text-align:center; display:block;" download>Загрузить</a>
                                <i>Пример входных данных</i>:
                                <img src="{{ url_for('static', filename='var7_18.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                                Для указанных входных максимально возможная сумма равна 10,4, в ответе надо записать число 10.
                           </p>
                           <form method="POST">
                                <label for="var7_18">Ответ:</label><br>
                                <input type="text" name_18="var7_18"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 19</b> Тип № 19 <a href="/zad_19">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45 камней.
                                Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче становится не менее 51.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу, в которой
                                будет 51 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 50.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника.
                                Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации, которая ему
                                может встретиться при различной игре противника.<br>
                                Известно, что Ваня выиграл своим первым ходом после неудачного
                                первого хода Пети. Укажите минимальное значение S, когда такая ситуация возможна.
                           </p>
                           <form method="POST">
                                <label for="var7_19">Ответ:</label><br>
                                <input type="text" name_19="var7_19"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 20</b> Тип № 20 <a href="/zad_20">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45
                                камней. Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче становится не менее 51.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу,
                                в которой будет 51 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 50.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах
                                противника. Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации,
                                которая ему может встретиться при различной игре противника.<br>
                                Найдите два таких значения S, при которых у Пети есть выигрышная стратегия,
                                причём одновременно выполняются два условия:<br>
                                — Петя не может выиграть за один ход;<br>
                                — Петя может выиграть своим вторым ходом независимо от того, как будет ходить Ваня.<br>
                                Найденные значения запишите в ответе в порядке возрастания без разделительных знаков.
                           </p>
                           <form method="POST">
                                <label for="var7_20">Ответ:</label><br>
                                <input type="text" name_20="var7_20"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 21</b> Тип № 21 <a href="/zad_21">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45 камней.
                                Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче становится не менее 51.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу,
                                в которой будет 51 или больше камней. В начальный момент в куче было S камней; 1 ≤ S ≤ 50.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при
                                любых ходах противника. Описать стратегию игрока — значит, описать, какой ход он должен
                                сделать в любой ситуации, которая ему может встретиться при различной игре противника.<br>
                                Найдите минимальное значение S, при котором одновременно выполняются два условия:<br>
                                — у Вани есть выигрышная стратегия, позволяющая ему выиграть первым или вторым ходом при любой игре Пети;<br>
                                — у Вани нет стратегии, которая позволит ему гарантированно выиграть первым ходом.
                           </p>
                           <form method="POST">
                                <label for="var7_21">Ответ:</label><br>
                                <input type="text" name_21="var7_21"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 22</b> Тип № 22 <a href="/zad_22">Прототипы</a><br>
                                В файле 22_21.xlsx содержится информация о совокупности N вычислительных процессов, которые могут выполняться
                                параллельно или последовательно. Будем говорить, что процесс B зависит от процесса A, если для выполнения
                                процесса B необходимы результаты выполнения процесса A. В этом случае процессы могут выполняться только последовательно.<br>
                                Информация о процессах представлена в файле в виде таблицы. В первом столбце таблицы указан идентификатор
                                процесса (ID), во втором столбце таблицы — время его выполнения в миллисекундах, в третьем столбце перечислены
                                с разделителем «;» ID процессов, от которых зависит данный процесс. Если процесс является независимым, то в таблице указано значение 0.<br>
                                Определите минимальное время, через которое завершится выполнение всей совокупности процессов,
                                при условии, что все независимые друг от друга процессы могут выполняться параллельно.<br>
                                Типовой пример организации данных в файле:<br><br>
                                <img src="{{ url_for('static', filename='var2_22.png') }}" alt="Схема дорог" style="max-width: 650px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br><br>
                                В данном случае независимые процессы 1 и 2 могут выполняться параллельно, при этом процесс 1 завершится через 4 мс, а процесс 2 — через
                                3 мс с момента старта. Процесс 3 может начаться только после завершения обоих процессов 1 и 2, то есть через 4 мс после старта.
                                Он длится 1 мс и закончится через 4 + 1 = 5 мс после старта. Выполнение процесса 4 может начаться только после завершения
                                процесса 3, то есть через 5 мс. Он длится 7 мс, так что минимальное время завершения всех процессов равно 5 + 7 = 12 мс.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=116505" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_22">Ответ:</label><br>
                                <input type="text" name_22="var7_22"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 23</b> Тип № 23 <a href="/zad_23">Прототипы</a><br>
                                Исполнитель РазДва преобразует число на экране. У исполнителя есть две команды, которым присвоены номера:<br>
                                1. Прибавить 1.<br>
                                2. Умножить на 2.<br>
                                Первая команда увеличивает число на экране на 1, вторая умножает его на 2.<br>
                                Программа для исполнителя РазДва — это последовательность команд.<br>
                                Сколько существует программ, которые преобразуют исходное число 2 в число
                                24 и при этом траектория вычислений содержит ровно одно из чисел 11 и 12?<br>
                                Траектория вычислений — это последовательность результатов выполнения всех команд программы.
                                Например, для программы 212 при исходном числе 4 траектория будет состоять из чисел 8, 9, 18.
                           </p>

                           <form method="POST">
                                <label for="var7_23">Ответ:</label><br>
                                <input type="text" name_23="var7_23"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 24</b> Тип № 24 <a href="/zad_24">Прототипы</a><br>
                                Текстовый файл содержит строки различной длины. Общий объём файла не превышает 1 Мбайт. Строки содержат только
                                заглавные буквы латинского алфавита (ABC…Z).<br>
                                Необходимо найти строку, содержащую наименьшее количество букв G (если таких строк несколько, надо взять
                                ту, которая находится в файле раньше), и определить, какая буква встречается в этой строке чаще всего.
                                Если таких букв несколько, надо взять ту, которая позже стоит в алфавите.<br>
                                Пример. Исходный файл:<br>
                                GIGA<br>
                                GABLAB<br>
                                AGAAA<br>
                                В этом примере в первой строке две буквы G, во второй и третьей — по одной.
                                Берём вторую строку, так как она находится в файле раньше. В этой строке чаще других
                                встречаются буквы A и B (по два раза), выбираем букву B, так как она позже стоит в алфавите.
                                В ответе для этого примера надо записать B.<br>
                                Для выполнения этого задания следует написать программу. Ниже приведён файл,
                                который необходимо обработать с помощью данного алгоритма.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=83826" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>

                           <form method="POST">
                                <label for="var7_24">Ответ:</label><br>
                                <input type="text" name_24="var7_24"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 25</b> Тип № 25 <a href="/zad_25">Прототипы</a><br>
                                Найдите все натуральные числа, принадлежащие отрезку [45 000 000; 50 000 000], у которых ровно пять
                                различных нечётных делителей (количество чётных делителей может быть любым). В ответе перечислите найденные числа в порядке возрастания.
                           </p>

                           <form method="POST">
                                <label for="var7_25">Ответ:</label><br>
                                <input type="text" name_25="var7_25" style="width: 100px;">
                                <input type="text" name_25_2="var7_25_2" style="width: 100px;"><br>
                                <input type="text" name_25_3="var7_25_3" style="width: 100px;">
                                <input type="text" name_25_4="var7_25_4" style="width: 100px;"><br>
                                <input type="text" name_25_5="var7_25_5" style="width: 100px;">
                                <input type="text" name_25_6="var7_25_6" style="width: 100px;"><br>
                                <input type="text" name_25_7="var7_25_7" style="width: 100px;">
                                <input type="text" name_25_8="var7_25_8" style="width: 100px;"><br>
                                <input type="text" name_25_9="var7_25_9" style="width: 100px;">
                                <input type="text" name_25_10="var7_25_10" style="width: 100px;">
                           </form>
                           <hr>    

                           <p>
                               <b>Задание 26</b> Тип № 26 <a href="/zad_26">Прототипы</a><br>
                                В текстовом файле записан набор натуральных чисел, не превышающих 10^9. Гарантируется, что все числа различны.
                                Необходимо определить, сколько в наборе таких пар чётных чисел, что их среднее арифметическое тоже присутствует в
                                файле, и чему равно наибольшее из средних арифметических таких пар.<br>
                                <b>Входные данные.</b><br>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=83828" style="text-align:center; display:block;" download>Загрузить</a>
                                Первая строка входного файла содержит целое число N — общее количество чисел в наборе. Каждая из следующих N строк содержит одно число.<br>
                                В ответе запишите два целых числа: сначала количество пар, затем наибольшее среднее арифметическое.<br>
                                <i>Пример входного файла:</i><br>
                                6<br>
                                3<br>
                                8<br>
                                14<br>
                                11<br>
                                2<br>
                                17 В данном случае есть две подходящие пары: 8 и 14 (среднее арифметическое 11), 14 и 2 (среднее арифметическое 8).
                                В ответе надо записать числа 2 и 11.
                           </p>

                           <form method="POST">
                                <label for="var6_26">Ответ:</label><br>
                                <input type="text" name_26="var7_26" style="width: 100px;">
                                <input type="text" name_26_2="var7_26_2" style="width: 100px;">
                           </form>
                           <hr>

                           <p>
                               <b>Задание 27</b> Тип № 27 <a href="/zad_27">Прототипы</a><br>
                                В текстовом файле записан набор пар натуральных чисел, не превышающих 10000. Необходимо выбрать из набора некоторые
                                пары так, чтобы второе число в каждой выбранной паре было нечётным, сумма бо́льших чисел во всех выбранных парах
                                была чётной, а сумма меньших — нечётной. Какую наибольшую сумму чисел во всех выбранных парах можно при этом получить?<br>
                                <b>Входные данные.</b>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=89423" style="text-align:center; display:block;" download>Файл A</a>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=89424" style="text-align:center; display:block;" download>Файл B</a>
                                Первая строка входного файла содержит целое число N — общее количество пар в наборе. Каждая из следующих N строк содержит пару чисел.<br>
                                <i>Пример входного файла:</i><br>
                                4<br>
                                5 3<br>
                                7 15<br>
                                7 14<br>
                                12 9 В данном случае есть три подходящие пары: (5, 3), (7, 15) и (12, 9). Пара (7, 14) не подходит,
                                так как в ней второе число чётное. Чтобы удовлетворить требования, надо взять пары (5, 3), (7, 15) и (12, 9).
                                Сумма бо́льших чисел в этом случае равна 32, сумма меньших равна 19. Общая сумма равна 51. В ответе надо указать число 51.<br>
                                Вам даны два входных файла (A и B), каждый из которых имеет описанную выше структуру.
                                В ответе укажите два числа: сначала значение искомой суммы для файла A, затем для файла B.
                           </p>

                           <form method="POST">
                                <label for="var7_27">Ответ:</label><br>
                                <input type="text" name_27="var7_27" style="width: 100px;">
                                <input type="text" name_27_2="var7_27_2" style="width: 100px;">
                           </form>
                           <hr>

                           <div id="outer">
                                <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="На главную"/>
                           </div>

                       </div>
                   </div>
               </body>
               </html>
            '''
    return render_template_string(html_content)


@app.route('/var_10')
def var_10():
    html_content = '''
               <!DOCTYPE html>
               <html lang="ru">
               <head>
                   <meta charset="UTF-8">
                   <meta name="viewport" content="width=device-width, initial-scale=1.0">
                   <meta name="description" content="ЕГЭ. Вариант 10">
                   <title>ЕГЭ. Вариант 10</title>
                   <link rel="stylesheet" href="2.css">

                   <style>
                   body {
                       font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                       margin: 0;
                       padding: 0;
                       color: #444;
                       background: #f4f4f9;
                       line-height: 1.6;
                   }


                   header {
                       background: linear-gradient(#314455, #5085A5);
                       color: #fff;
                       text-align: center;
                       padding: 2rem 0;
                       box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                   }

                   header h1 {
                       margin: 0;
                       font-size: 2.5rem;
                       letter-spacing: 1px;
                   }


                   header p {
                       font-size: 1.2rem;
                       margin-top: 0.5rem;
                   }

                   nav {
                       text-align: center;
                       padding: 0.7rem 0;
                       position: sticky;
                       top: 0;
                       z-index: 1000;
                   }

                   nav a {
                       color: #000000;
                       text-decoration: none;
                       margin: 0 1rem;
                       font-size: 1.1rem;
                       transition: color 0.3s ease;
                   }

                   nav a:hover {
                       color: #DAA520;
                   }



                   .attraction {
                       background: #fff;
                       border-radius: 8px;
                       margin-bottom: 2rem;
                       overflow: hidden;
                       box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                       transition: transform 0.3s ease, box-shadow 0.3s ease;

                   }


                   .attraction h2 {
                       margin: 1rem 0 0.5rem;
                       font-size: 1.8rem;
                       color: #333;
                       text-align: center;
                   }

                   .attraction p {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 50px;

                   }

                   .attraction form {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 37px;

                   }


                   #outer
                   {
                       width:100%;
                       text-align: center;
                   }

                   .text-for-jobtype {
                     display: none;
                   }

                   #jt-webapp:checked~#t-webapp {
                     display: block;
                   }


               </style>
               </head>
               <body>
                   <header>
                       <h1>Вариант 10</h1>
                       <p>ЕГЭ. Информатика</p>
                   </header>

                   <div class="container">
                       <div class="attraction" id="var10">
                            <p>
                               <b>Задание 1</b> Тип № 1 <a href="/zad_1">Прототипы</a><br>
                               На рисунке справа схема дорог Н-ского района изображена в виде графа; в таблице слева содержатся сведения о протяжённости каждой из
                               этих дорог (в километрах).<br><br>
                               <img src="{{ url_for('static', filename='var3_1.png') }}" alt="Схема дорог" style="max-width: 600px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Так как таблицу и схему рисовали независимо друг от друга, то нумерация населённых пунктов в таблице никак не связана с буквенными
                               обозначениями на графе. Определите, какова длина дороги из пункта Г в пункт Ж. В ответе запишите целое число — так, как оно указано в таблице.
                            </p>
                            <form method="POST">
                                <label for="var3_1">Ответ:</label><br>
                                <input type="text" name_1="var3_1"><br>
                            </form>
                            <hr>

                            <p>
                               <b>Задание 2</b> Тип № 2 <a href="/zad_2">Прототипы</a><br>
                                Логическая функция F задаётся выражением ((w → ¬x) ≡ (z → y)) ∧ (y ∨ w).<br>
                                Дан частично заполненный фрагмент, содержащий неповторяющиеся строки таблицы истинности функции F.<br>
                                Определите, какому столбцу таблицы истинности соответствует каждая из переменных x, y, z, w.<br><br>
                               <img src="{{ url_for('static', filename='var7_2.png') }}" alt="Схема дорог" style="max-width: 620px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               В ответе напишите буквы x, y, z, w в том порядке, в котором идут соответствующие им столбцы (сначала буква, соответствующая
                               первому столбцу; затем буква, соответствующая второму столбцу, и т.д.). Буквы в ответе пишите подряд, никаких разделителей
                               между буквами ставить не нужно.
                           </p>
                           <form method="POST">
                                <label for="var7_2">Ответ:</label><br>
                                <input type="text" name_2="var7_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 3</b> Тип № 3 <a href="/zad_3">Прототипы</a><br>
                               В файле приведён фрагмент базы данных «Продукты» о поставках товаров в магазины районов города. База данных состоит из трёх таблиц.
                               <a href="https://inf-ege.sdamgia.ru/get_file?id=98723" style="text-align:center; display:block;" download>Загрузить</a>
                               Таблица «Движение товаров» содержит записи о поставках товаров в магазины города в первой декаде июня 2021 г. и о продаже
                               товаров в этот же период. Таблица «Товар» содержит данные о товарах. Таблица «Магазин» содержит адреса магазинов.<br>
                                На рисунке приведена схема базы данных, содержащая все поля каждой таблицы и связи между ними.<br>
                               <img src="{{ url_for('static', filename='var6_3.png') }}" alt="Схема дорог" style="max-width: 800px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Используя информацию из приведённой базы данных, определите, сколько килограммов кофе всех видов поступило за указанный период
                               в магазины Октябрьского района.<br>
                           </p>

                           <form method="POST">
                                <label for="var7_3">Ответ:</label><br>
                                <input type="text" name_3="var7_3"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 4</b> Тип № 4 <a href="/zad_4">Прототипы</a><br>
                               По каналу связи передаются сообщения, содержащие только четыре буквы: М, О, Р, Е; для передачи используется двоичный код,
                               удовлетворяющий условию Фано. Для букв О, Р, Е используются такие кодовые слова: О — 111, Р — 0, Е — 100.<br>
                                Укажите кратчайшее кодовое слово для буквы М. Если таких кодов несколько, укажите код с наибольшим числовым значением.<br>
                                <b>Примечание.</b> Условие Фано означает, что ни одно кодовое слово не является началом другого кодового слова.
                           </p>

                           <form method="POST">
                                <label for="var7_4">Ответ:</label><br>
                                <input type="text" name_4="var7_4"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 5</b> Тип № 5 <a href="/zad_5">Прототипы</a><br>
                                Автомат обрабатывает натуральное число N по следующему алгоритму:<br>
                                1. Строится двоичная запись числа N без ведущих нулей.<br>
                                2. Если в полученной записи единиц больше, чем нулей, то справа
                                приписывается единица. Если нулей больше или нулей и единиц поровну, справа приписывается ноль.<br>
                                3. Полученное число переводится в десятичную запись и выводится на экран.<br>
                                Пример. Дано число N = 13. Алгоритм работает следующим образом.<br>
                                1. Двоичная запись числа N: 1101.<br>
                                2. В записи больше единиц, справа приписывается единица: 11011.<br>
                                3. На экран выводится десятичное значение полученного числа 27.<br>
                                Какое наименьшее число, превышающее 100, может получиться в результате работы автомата?
                           </p>

                           <form method="POST">
                                <label for="var7_5">Ответ:</label><br>
                                <input type="text" name_5="var7_5"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 6</b> Тип № 6 <a href="/zad_6">Прототипы</a><br>
                               Исполнитель Черепаха действует на плоскости с декартовой системой координат. В начальный момент Черепаха находится в начале
                               координат, её голова направлена вдоль положительного направления оси ординат, хвост опущен. При опущенном хвосте
                               Черепаха оставляет на поле след в виде линии. В каждый конкретный момент известно положение исполнителя и направление
                               его движения. У исполнителя существует две команды: Вперёд n (где n — целое число), вызывающая передвижение Черепахи
                               на n единиц в том направлении, куда указывает её голова, и Направо m (где m — целое число), вызывающая изменение
                               направления движения на m градусов по часовой стрелке. Запись <b>Повтори k [Команда1 Команда2 … КомандаS]</b> означает,
                               что последовательность из S команд повторится k раз. Черепахе был дан для исполнения следующий алгоритм:
                               <b>Повтори 12 [Направо 60 Вперёд 1 Направо 60 Вперёд 1 Направо 270]</b>.<br>
                                Определите, сколько точек с целочисленными координатами будут находиться внутри области, ограниченной линией,
                                заданной данным алгоритмом. Точки на линии учитывать не следует.
                           </p>
                           <form method="POST">
                                <label for="var7_6">Ответ:</label><br>
                                <input type="text" name_6="var7_6"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 7</b> Тип № 7 <a href="/zad_7">Прототипы</a><br>
                               Автоматическая фотокамера производит растровые изображения размером 1024 на 600 пикселей. При этом объём файла с изображением не может
                               превышать 300 Кбайт, упаковка данных не производится. Какое максимальное количество цветов можно использовать в палитре?
                           </p>
                           <form method="POST">
                                <label for="var7_7">Ответ:</label><br>
                                <input type="text" name_7="var7_7"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 8</b> Тип № 8 <a href="/zad_8">Прототипы</a><br>
                               Ольга составляет таблицу кодовых слов для передачи сообщений, каждому сообщению соответствует своё кодовое слово.
                               В качестве кодовых слов Ольга использует 4-буквенные слова, в которых есть только буквы A, B, C, D, X, Y.
                               При этом первая буква кодового слова — это буква X или Y, а далее в кодовом слове буквы X и Y не встречаются.
                               Сколько различных кодовых слов может использовать Ольга?
                           </p>
                           <form method="POST">
                                <label for="var7_8">Ответ:</label><br>
                                <input type="text" name_8="var7_8"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 9</b> Тип № 9 <a href="/zad_9">Прототипы</a><br>
                                В каждой строке электронной таблицы записаны шесть натуральных чисел. Определите количество строк таблицы,
                                содержащих числа, для которых одновременно выполнены все следующие условия:<br>
                                — максимальное число встречается в строке ровно один раз;<br>
                                — хотя бы одно число в строке повторяется более одного раза;<br>
                                — максимальное число в строке превышает среднее арифметическое всех остальных чисел этой строки более чем в три раза.<br>
                                В ответе запишите число — количество строк, для которых выполнены эти условия.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=134770" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_9">Ответ:</label><br>
                                <input type="text" name_9="var7_9"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 10</b> Тип № 10 <a href="/zad_10">Прототипы</a><br>
                                Определите, сколько раз в тексте произведения Н.В.Гоголя «Нос» встречается существительное «шерсть» в любом падеже.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=78926" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_10">Ответ:</label><br>
                                <input type="text" name_10="var7_10"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 11</b> Тип № 11 <a href="/zad_11">Прототипы</a><br>
                               При регистрации в компьютерной системе каждому пользователю выдаётся пароль, состоящий из 20 символов и содержащий только
                               заглавные буквы латинского алфавита — всего 26 возможных символов. В базе данных для хранения сведений о каждом
                               пользователе отведено одинаковое и минимально возможное целое число байтов. При этом используют посимвольное кодирование
                               паролей, все символы кодируют одинаковым и минимально возможным количеством битов. Кроме собственно пароля, для каждого
                               пользователя в системе хранятся дополнительные сведения, для чего выделено целое число байтов; это число одно и то же для
                               всех пользователей. Для хранения сведений о 25 пользователях потребовалось 500 байт. Сколько байтов выделено для хранения
                               дополнительных сведений об одном пользователе? В ответе запишите только целое число — количество байтов.
                           </p>
                           <form method="POST">
                                <label for="var7_11">Ответ:</label><br>
                                <input type="text" name_11="var7_11"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 12</b> Тип № 12 <a href="/zad_12">Прототипы</a><br>
                                Исполнитель Редактор получает на вход строку цифр и преобразует её. Редактор может выполнять две команды,
                                в обеих командах v и w обозначают цепочки цифр.<br>
                                А) заменить (v, w).<br>
                                Эта команда заменяет в строке первое слева вхождение цепочки v на цепочку w.
                                Например, выполнение команды заменить (111, 27) преобразует строку 05111150 в строку 0527150.<br>
                                Если в строке нет вхождений цепочки v, то выполнение команды заменить (v, w) не меняет эту строку.<br>
                                Б) нашлось (v).<br>
                                Эта команда проверяет, встречается ли цепочка v в строке исполнителя Редактор.
                                Если она встречается, то команда возвращает логическое значение «истина», в
                                противном случае возвращает значение «ложь». Строка исполнителя при этом не изменяется.<br>
                                Какая строка получится в результате применения приведённой ниже программы к строке, состоящей из 99 единиц?<br>
                                НАЧАЛО<br>
                                ПОКА нашлось (111)<br>
                                ЕСЛИ нашлось (222)<br>
                                ТО заменить (222, 1)<br>
                                ИНАЧЕ заменить (111, 2)<br>
                                КОНЕЦ ЕСЛИ<br>
                                КОНЕЦ ПОКА<br>
                                КОНЕЦ

                           </p>
                           <form method="POST">
                                <label for="var7_12">Ответ:</label><br>
                                <input type="text" name_12="var7_12"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 13</b> Тип № 13 <a href="/zad_13">Прототипы</a><br>
                                В терминологии сетей TCP/IP маской сети называется двоичное число, определяющее, какая часть IP-адреса узла сети относится к адресу
                                сети, а какая — к адресу самого узла в этой сети. При этом в двоичном представлении маски сначала
                                (в старших разрядах) стоят единицы, а затем с некоторого разряда — нули. Обычно маска записывается по тем же правилам,
                                что и IP-адрес, — в виде четырёх байт, причём каждый байт записывается в виде десятичного числа.
                                Адрес сети получается в результате применения поразрядной конъюнкции к IP-адресу узла и маске.<br>
                                Например, если IP-адрес узла равен 231.32.255.131, а маска равна 255.255.240.0, то адрес сети равен 231.32.240.0.
                                Для узла с IP-адресом 218.159.208.24 адрес сети равен 218.159.192.0. Чему равно наибольшее возможное значение
                                третьего слева байта маски? Ответ запишите в виде десятичного числа.
                           </p>
                           <form method="POST">
                                <label for="var7_13">Ответ:</label><br>
                                <input type="text" name_13="var7_13"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 14</b> Тип № 14 <a href="/zad_14">Прототипы</a><br>
                                Значение выражения 125^5 + 25^9 − 30? записали в системе счисления с основанием 5.<br>
                                Сколько цифр 4 содержится в этой записи?
                           </p>
                           <form method="POST">
                                <label for="var7_14">Ответ:</label><br>
                                <input type="text" name_14="var7_14"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 15</b> Тип № 15 <a href="/zad_15">Прототипы</a><br>
                                Для какого наименьшего целого неотрицательного числа A выражение<br>
                                (x * y < A) ∨ (x < y) ∨ (x ≥ 12)<br>
                                тождественно истинно, то есть принимает значение 1 при любых целых неотрицательных x и y?
                           </p>
                           <form method="POST">
                                <label for="var7_15">Ответ:</label><br>
                                <input type="text" name_15="var7_15"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 16</b> Тип № 16 <a href="/zad_16">Прототипы</a><br>
                                Алгоритм вычисления значения функции F(n), где n — натуральное число, задан следующими соотношениями:<br>
                                F(n) = n + 1 при n ≤ 2;<br>
                                F(n) = F(n − 1) + 3 · F(n − 2) при n > 2.<br>
                                Чему равно значение функции F(4)? В ответе запишите только натуральное число.
                           </p>
                           <form method="POST">
                                <label for="var7_16">Ответ:</label><br>
                                <input type="text" name_16="var7_16"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 17</b> Тип № 17 <a href="/zad_17">Прототипы</a><br>
                                В файле содержится последовательность из 10000 целых положительных чисел. Каждое число не превышает 10000.
                                Определите и запишите в ответе сначала количество пар элементов последовательности, у которых разность элементов
                                кратна 60 и хотя бы один из элементов кратен 15, затем максимальную из разностей элементов таких пар. В данной
                                задаче под парой подразумевается два различных элемента последовательности. Порядок элементов в паре не важен.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=91281" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_17">Ответ:</label><br>
                                <input type="text" name="var7_17"><br>
                                <input type="text" name_17="var7_17_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 18</b> Тип № 18 <a href="/zad_18">Прототипы</a><br>
                                Дана последовательность вещественных чисел. Из неё необходимо выбрать несколько подряд идущих чисел так, чтобы каждое
                                следующее число было меньше предыдущего. Какую максимальную сумму могут иметь выбранные числа?<br>
                                В ответе запишите только целую часть максимально возможной суммы. Исходная последовательность записана в виде одного
                                столбца электронной таблицы.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=76811" style="text-align:center; display:block;" download>Загрузить</a>
                                <i>Пример входных данных</i>:
                                <img src="{{ url_for('static', filename='var7_18.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                                Для указанных входных максимально возможная сумма равна 10,4, в ответе надо записать число 10.
                           </p>
                           <form method="POST">
                                <label for="var7_18">Ответ:</label><br>
                                <input type="text" name_18="var7_18"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 19</b> Тип № 19 <a href="/zad_19">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45 камней.
                                Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче становится не менее 51.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу, в которой
                                будет 51 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 50.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника.
                                Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации, которая ему
                                может встретиться при различной игре противника.<br>
                                Известно, что Ваня выиграл своим первым ходом после неудачного
                                первого хода Пети. Укажите минимальное значение S, когда такая ситуация возможна.
                           </p>
                           <form method="POST">
                                <label for="var7_19">Ответ:</label><br>
                                <input type="text" name_19="var7_19"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 20</b> Тип № 20 <a href="/zad_20">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45
                                камней. Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче становится не менее 51.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу,
                                в которой будет 51 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 50.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах
                                противника. Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации,
                                которая ему может встретиться при различной игре противника.<br>
                                Найдите два таких значения S, при которых у Пети есть выигрышная стратегия,
                                причём одновременно выполняются два условия:<br>
                                — Петя не может выиграть за один ход;<br>
                                — Петя может выиграть своим вторым ходом независимо от того, как будет ходить Ваня.<br>
                                Найденные значения запишите в ответе в порядке возрастания без разделительных знаков.
                           </p>
                           <form method="POST">
                                <label for="var7_20">Ответ:</label><br>
                                <input type="text" name_20="var7_20"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 21</b> Тип № 21 <a href="/zad_21">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45 камней.
                                Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче становится не менее 51.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу,
                                в которой будет 51 или больше камней. В начальный момент в куче было S камней; 1 ≤ S ≤ 50.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при
                                любых ходах противника. Описать стратегию игрока — значит, описать, какой ход он должен
                                сделать в любой ситуации, которая ему может встретиться при различной игре противника.<br>
                                Найдите минимальное значение S, при котором одновременно выполняются два условия:<br>
                                — у Вани есть выигрышная стратегия, позволяющая ему выиграть первым или вторым ходом при любой игре Пети;<br>
                                — у Вани нет стратегии, которая позволит ему гарантированно выиграть первым ходом.
                           </p>
                           <form method="POST">
                                <label for="var7_21">Ответ:</label><br>
                                <input type="text" name_21="var7_21"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 22</b> Тип № 22 <a href="/zad_22">Прототипы</a><br>
                                В файле 22_21.xlsx содержится информация о совокупности N вычислительных процессов, которые могут выполняться
                                параллельно или последовательно. Будем говорить, что процесс B зависит от процесса A, если для выполнения
                                процесса B необходимы результаты выполнения процесса A. В этом случае процессы могут выполняться только последовательно.<br>
                                Информация о процессах представлена в файле в виде таблицы. В первом столбце таблицы указан идентификатор
                                процесса (ID), во втором столбце таблицы — время его выполнения в миллисекундах, в третьем столбце перечислены
                                с разделителем «;» ID процессов, от которых зависит данный процесс. Если процесс является независимым, то в таблице указано значение 0.<br>
                                Определите минимальное время, через которое завершится выполнение всей совокупности процессов,
                                при условии, что все независимые друг от друга процессы могут выполняться параллельно.<br>
                                Типовой пример организации данных в файле:<br><br>
                                <img src="{{ url_for('static', filename='var2_22.png') }}" alt="Схема дорог" style="max-width: 650px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br><br>
                                В данном случае независимые процессы 1 и 2 могут выполняться параллельно, при этом процесс 1 завершится через 4 мс, а процесс 2 — через
                                3 мс с момента старта. Процесс 3 может начаться только после завершения обоих процессов 1 и 2, то есть через 4 мс после старта.
                                Он длится 1 мс и закончится через 4 + 1 = 5 мс после старта. Выполнение процесса 4 может начаться только после завершения
                                процесса 3, то есть через 5 мс. Он длится 7 мс, так что минимальное время завершения всех процессов равно 5 + 7 = 12 мс.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=116505" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_22">Ответ:</label><br>
                                <input type="text" name_22="var7_22"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 23</b> Тип № 23 <a href="/zad_23">Прототипы</a><br>
                                Исполнитель РазДва преобразует число на экране. У исполнителя есть две команды, которым присвоены номера:<br>
                                1. Прибавить 1.<br>
                                2. Умножить на 2.<br>
                                Первая команда увеличивает число на экране на 1, вторая умножает его на 2.<br>
                                Программа для исполнителя РазДва — это последовательность команд.<br>
                                Сколько существует программ, которые преобразуют исходное число 2 в число
                                24 и при этом траектория вычислений содержит ровно одно из чисел 11 и 12?<br>
                                Траектория вычислений — это последовательность результатов выполнения всех команд программы.
                                Например, для программы 212 при исходном числе 4 траектория будет состоять из чисел 8, 9, 18.
                           </p>

                           <form method="POST">
                                <label for="var7_23">Ответ:</label><br>
                                <input type="text" name_23="var7_23"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 24</b> Тип № 24 <a href="/zad_24">Прототипы</a><br>
                                Текстовый файл содержит строки различной длины. Общий объём файла не превышает 1 Мбайт. Строки содержат только
                                заглавные буквы латинского алфавита (ABC…Z).<br>
                                Необходимо найти строку, содержащую наименьшее количество букв G (если таких строк несколько, надо взять
                                ту, которая находится в файле раньше), и определить, какая буква встречается в этой строке чаще всего.
                                Если таких букв несколько, надо взять ту, которая позже стоит в алфавите.<br>
                                Пример. Исходный файл:<br>
                                GIGA<br>
                                GABLAB<br>
                                AGAAA<br>
                                В этом примере в первой строке две буквы G, во второй и третьей — по одной.
                                Берём вторую строку, так как она находится в файле раньше. В этой строке чаще других
                                встречаются буквы A и B (по два раза), выбираем букву B, так как она позже стоит в алфавите.
                                В ответе для этого примера надо записать B.<br>
                                Для выполнения этого задания следует написать программу. Ниже приведён файл,
                                который необходимо обработать с помощью данного алгоритма.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=83826" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>

                           <form method="POST">
                                <label for="var7_24">Ответ:</label><br>
                                <input type="text" name_24="var7_24"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 25</b> Тип № 25 <a href="/zad_25">Прототипы</a><br>
                                Найдите все натуральные числа, принадлежащие отрезку [45 000 000; 50 000 000], у которых ровно пять
                                различных нечётных делителей (количество чётных делителей может быть любым). В ответе перечислите найденные числа в порядке возрастания.
                           </p>

                           <form method="POST">
                                <label for="var7_25">Ответ:</label><br>
                                <input type="text" name_25="var7_25" style="width: 100px;">
                                <input type="text" name_25_2="var7_25_2" style="width: 100px;"><br>
                                <input type="text" name_25_3="var7_25_3" style="width: 100px;">
                                <input type="text" name_25_4="var7_25_4" style="width: 100px;"><br>
                                <input type="text" name_25_5="var7_25_5" style="width: 100px;">
                                <input type="text" name_25_6="var7_25_6" style="width: 100px;"><br>
                                <input type="text" name_25_7="var7_25_7" style="width: 100px;">
                                <input type="text" name_25_8="var7_25_8" style="width: 100px;"><br>
                                <input type="text" name_25_9="var7_25_9" style="width: 100px;">
                                <input type="text" name_25_10="var7_25_10" style="width: 100px;">
                           </form>
                           <hr>    

                           <p>
                               <b>Задание 26</b> Тип № 26 <a href="/zad_26">Прототипы</a><br>
                                В текстовом файле записан набор натуральных чисел, не превышающих 10^9. Гарантируется, что все числа различны.
                                Необходимо определить, сколько в наборе таких пар чётных чисел, что их среднее арифметическое тоже присутствует в
                                файле, и чему равно наибольшее из средних арифметических таких пар.<br>
                                <b>Входные данные.</b><br>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=83828" style="text-align:center; display:block;" download>Загрузить</a>
                                Первая строка входного файла содержит целое число N — общее количество чисел в наборе. Каждая из следующих N строк содержит одно число.<br>
                                В ответе запишите два целых числа: сначала количество пар, затем наибольшее среднее арифметическое.<br>
                                <i>Пример входного файла:</i><br>
                                6<br>
                                3<br>
                                8<br>
                                14<br>
                                11<br>
                                2<br>
                                17 В данном случае есть две подходящие пары: 8 и 14 (среднее арифметическое 11), 14 и 2 (среднее арифметическое 8).
                                В ответе надо записать числа 2 и 11.
                           </p>

                           <form method="POST">
                                <label for="var6_26">Ответ:</label><br>
                                <input type="text" name_26="var7_26" style="width: 100px;">
                                <input type="text" name_26_2="var7_26_2" style="width: 100px;">
                           </form>
                           <hr>

                           <p>
                               <b>Задание 27</b> Тип № 27 <a href="/zad_27">Прототипы</a><br>
                                В текстовом файле записан набор пар натуральных чисел, не превышающих 10000. Необходимо выбрать из набора некоторые
                                пары так, чтобы второе число в каждой выбранной паре было нечётным, сумма бо́льших чисел во всех выбранных парах
                                была чётной, а сумма меньших — нечётной. Какую наибольшую сумму чисел во всех выбранных парах можно при этом получить?<br>
                                <b>Входные данные.</b>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=89423" style="text-align:center; display:block;" download>Файл A</a>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=89424" style="text-align:center; display:block;" download>Файл B</a>
                                Первая строка входного файла содержит целое число N — общее количество пар в наборе. Каждая из следующих N строк содержит пару чисел.<br>
                                <i>Пример входного файла:</i><br>
                                4<br>
                                5 3<br>
                                7 15<br>
                                7 14<br>
                                12 9 В данном случае есть три подходящие пары: (5, 3), (7, 15) и (12, 9). Пара (7, 14) не подходит,
                                так как в ней второе число чётное. Чтобы удовлетворить требования, надо взять пары (5, 3), (7, 15) и (12, 9).
                                Сумма бо́льших чисел в этом случае равна 32, сумма меньших равна 19. Общая сумма равна 51. В ответе надо указать число 51.<br>
                                Вам даны два входных файла (A и B), каждый из которых имеет описанную выше структуру.
                                В ответе укажите два числа: сначала значение искомой суммы для файла A, затем для файла B.
                           </p>

                           <form method="POST">
                                <label for="var7_27">Ответ:</label><br>
                                <input type="text" name_27="var7_27" style="width: 100px;">
                                <input type="text" name_27_2="var7_27_2" style="width: 100px;">
                           </form>
                           <hr>

                           <div id="outer">
                                <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="На главную"/>
                           </div>

                       </div>
                   </div>
               </body>
               </html>
            '''
    return render_template_string(html_content)


@app.route('/var_11')
def var_11():
    html_content = '''
               <!DOCTYPE html>
               <html lang="ru">
               <head>
                   <meta charset="UTF-8">
                   <meta name="viewport" content="width=device-width, initial-scale=1.0">
                   <meta name="description" content="ЕГЭ. Вариант 11">
                   <title>ЕГЭ. Вариант 11</title>
                   <link rel="stylesheet" href="2.css">

                   <style>
                   body {
                       font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                       margin: 0;
                       padding: 0;
                       color: #444;
                       background: #f4f4f9;
                       line-height: 1.6;
                   }


                   header {
                       background: linear-gradient(#314455, #5085A5);
                       color: #fff;
                       text-align: center;
                       padding: 2rem 0;
                       box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                   }

                   header h1 {
                       margin: 0;
                       font-size: 2.5rem;
                       letter-spacing: 1px;
                   }


                   header p {
                       font-size: 1.2rem;
                       margin-top: 0.5rem;
                   }

                   nav {
                       text-align: center;
                       padding: 0.7rem 0;
                       position: sticky;
                       top: 0;
                       z-index: 1000;
                   }

                   nav a {
                       color: #000000;
                       text-decoration: none;
                       margin: 0 1rem;
                       font-size: 1.1rem;
                       transition: color 0.3s ease;
                   }

                   nav a:hover {
                       color: #DAA520;
                   }



                   .attraction {
                       background: #fff;
                       border-radius: 8px;
                       margin-bottom: 2rem;
                       overflow: hidden;
                       box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                       transition: transform 0.3s ease, box-shadow 0.3s ease;

                   }


                   .attraction h2 {
                       margin: 1rem 0 0.5rem;
                       font-size: 1.8rem;
                       color: #333;
                       text-align: center;
                   }

                   .attraction p {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 50px;

                   }

                   .attraction form {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 37px;

                   }


                   #outer
                   {
                       width:100%;
                       text-align: center;
                   }

                   .text-for-jobtype {
                     display: none;
                   }

                   #jt-webapp:checked~#t-webapp {
                     display: block;
                   }


               </style>
               </head>
               <body>
                   <header>
                       <h1>Вариант 11</h1>
                       <p>ЕГЭ. Информатика</p>
                   </header>

                   <div class="container">
                       <div class="attraction" id="var11">
                            <p>
                               <b>Задание 1</b> Тип № 1 <a href="/zad_1">Прототипы</a><br>
                               На рисунке справа схема дорог Н-ского района изображена в виде графа; в таблице слева содержатся сведения о протяжённости каждой из
                               этих дорог (в километрах).<br><br>
                               <img src="{{ url_for('static', filename='var4_1.png') }}" alt="Схема дорог" style="max-width: 600px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Так как таблицу и схему рисовали независимо друг от друга, то нумерация населённых пунктов в таблице никак не связана с буквенными
                               обозначениями на графе. Определите, какова длина дороги из пункта Г в пункт Ж. В ответе запишите целое число — так, как оно указано в таблице.
                            </p>
                            <form method="POST">
                                <label for="var4_1">Ответ:</label><br>
                                <input type="text" name_1="var4_1"><br>
                            </form>
                            <hr>

                            <p>
                               <b>Задание 2</b> Тип № 2 <a href="/zad_2">Прототипы</a><br>
                                Логическая функция F задаётся выражением ((w → ¬x) ≡ (z → y)) ∧ (y ∨ w).<br>
                                Дан частично заполненный фрагмент, содержащий неповторяющиеся строки таблицы истинности функции F.<br>
                                Определите, какому столбцу таблицы истинности соответствует каждая из переменных x, y, z, w.<br><br>
                               <img src="{{ url_for('static', filename='var7_2.png') }}" alt="Схема дорог" style="max-width: 620px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               В ответе напишите буквы x, y, z, w в том порядке, в котором идут соответствующие им столбцы (сначала буква, соответствующая
                               первому столбцу; затем буква, соответствующая второму столбцу, и т.д.). Буквы в ответе пишите подряд, никаких разделителей
                               между буквами ставить не нужно.
                           </p>
                           <form method="POST">
                                <label for="var7_2">Ответ:</label><br>
                                <input type="text" name_2="var7_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 3</b> Тип № 3 <a href="/zad_3">Прототипы</a><br>
                               В файле приведён фрагмент базы данных «Продукты» о поставках товаров в магазины районов города. База данных состоит из трёх таблиц.
                               <a href="https://inf-ege.sdamgia.ru/get_file?id=98723" style="text-align:center; display:block;" download>Загрузить</a>
                               Таблица «Движение товаров» содержит записи о поставках товаров в магазины города в первой декаде июня 2021 г. и о продаже
                               товаров в этот же период. Таблица «Товар» содержит данные о товарах. Таблица «Магазин» содержит адреса магазинов.<br>
                                На рисунке приведена схема базы данных, содержащая все поля каждой таблицы и связи между ними.<br>
                               <img src="{{ url_for('static', filename='var6_3.png') }}" alt="Схема дорог" style="max-width: 800px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Используя информацию из приведённой базы данных, определите, сколько килограммов кофе всех видов поступило за указанный период
                               в магазины Октябрьского района.<br>
                           </p>

                           <form method="POST">
                                <label for="var7_3">Ответ:</label><br>
                                <input type="text" name_3="var7_3"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 4</b> Тип № 4 <a href="/zad_4">Прототипы</a><br>
                               По каналу связи передаются сообщения, содержащие только четыре буквы: М, О, Р, Е; для передачи используется двоичный код,
                               удовлетворяющий условию Фано. Для букв О, Р, Е используются такие кодовые слова: О — 111, Р — 0, Е — 100.<br>
                                Укажите кратчайшее кодовое слово для буквы М. Если таких кодов несколько, укажите код с наибольшим числовым значением.<br>
                                <b>Примечание.</b> Условие Фано означает, что ни одно кодовое слово не является началом другого кодового слова.
                           </p>

                           <form method="POST">
                                <label for="var7_4">Ответ:</label><br>
                                <input type="text" name_4="var7_4"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 5</b> Тип № 5 <a href="/zad_5">Прототипы</a><br>
                                Автомат обрабатывает натуральное число N по следующему алгоритму:<br>
                                1. Строится двоичная запись числа N без ведущих нулей.<br>
                                2. Если в полученной записи единиц больше, чем нулей, то справа
                                приписывается единица. Если нулей больше или нулей и единиц поровну, справа приписывается ноль.<br>
                                3. Полученное число переводится в десятичную запись и выводится на экран.<br>
                                Пример. Дано число N = 13. Алгоритм работает следующим образом.<br>
                                1. Двоичная запись числа N: 1101.<br>
                                2. В записи больше единиц, справа приписывается единица: 11011.<br>
                                3. На экран выводится десятичное значение полученного числа 27.<br>
                                Какое наименьшее число, превышающее 100, может получиться в результате работы автомата?
                           </p>

                           <form method="POST">
                                <label for="var7_5">Ответ:</label><br>
                                <input type="text" name_5="var7_5"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 6</b> Тип № 6 <a href="/zad_6">Прототипы</a><br>
                               Исполнитель Черепаха действует на плоскости с декартовой системой координат. В начальный момент Черепаха находится в начале
                               координат, её голова направлена вдоль положительного направления оси ординат, хвост опущен. При опущенном хвосте
                               Черепаха оставляет на поле след в виде линии. В каждый конкретный момент известно положение исполнителя и направление
                               его движения. У исполнителя существует две команды: Вперёд n (где n — целое число), вызывающая передвижение Черепахи
                               на n единиц в том направлении, куда указывает её голова, и Направо m (где m — целое число), вызывающая изменение
                               направления движения на m градусов по часовой стрелке. Запись <b>Повтори k [Команда1 Команда2 … КомандаS]</b> означает,
                               что последовательность из S команд повторится k раз. Черепахе был дан для исполнения следующий алгоритм:
                               <b>Повтори 12 [Направо 60 Вперёд 1 Направо 60 Вперёд 1 Направо 270]</b>.<br>
                                Определите, сколько точек с целочисленными координатами будут находиться внутри области, ограниченной линией,
                                заданной данным алгоритмом. Точки на линии учитывать не следует.
                           </p>
                           <form method="POST">
                                <label for="var7_6">Ответ:</label><br>
                                <input type="text" name_6="var7_6"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 7</b> Тип № 7 <a href="/zad_7">Прототипы</a><br>
                               Автоматическая фотокамера производит растровые изображения размером 1024 на 600 пикселей. При этом объём файла с изображением не может
                               превышать 300 Кбайт, упаковка данных не производится. Какое максимальное количество цветов можно использовать в палитре?
                           </p>
                           <form method="POST">
                                <label for="var7_7">Ответ:</label><br>
                                <input type="text" name_7="var7_7"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 8</b> Тип № 8 <a href="/zad_8">Прототипы</a><br>
                               Ольга составляет таблицу кодовых слов для передачи сообщений, каждому сообщению соответствует своё кодовое слово.
                               В качестве кодовых слов Ольга использует 4-буквенные слова, в которых есть только буквы A, B, C, D, X, Y.
                               При этом первая буква кодового слова — это буква X или Y, а далее в кодовом слове буквы X и Y не встречаются.
                               Сколько различных кодовых слов может использовать Ольга?
                           </p>
                           <form method="POST">
                                <label for="var7_8">Ответ:</label><br>
                                <input type="text" name_8="var7_8"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 9</b> Тип № 9 <a href="/zad_9">Прототипы</a><br>
                                В каждой строке электронной таблицы записаны шесть натуральных чисел. Определите количество строк таблицы,
                                содержащих числа, для которых одновременно выполнены все следующие условия:<br>
                                — максимальное число встречается в строке ровно один раз;<br>
                                — хотя бы одно число в строке повторяется более одного раза;<br>
                                — максимальное число в строке превышает среднее арифметическое всех остальных чисел этой строки более чем в три раза.<br>
                                В ответе запишите число — количество строк, для которых выполнены эти условия.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=134770" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_9">Ответ:</label><br>
                                <input type="text" name_9="var7_9"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 10</b> Тип № 10 <a href="/zad_10">Прототипы</a><br>
                                Определите, сколько раз в тексте произведения Н.В.Гоголя «Нос» встречается существительное «шерсть» в любом падеже.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=78926" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_10">Ответ:</label><br>
                                <input type="text" name_10="var7_10"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 11</b> Тип № 11 <a href="/zad_11">Прототипы</a><br>
                               При регистрации в компьютерной системе каждому пользователю выдаётся пароль, состоящий из 20 символов и содержащий только
                               заглавные буквы латинского алфавита — всего 26 возможных символов. В базе данных для хранения сведений о каждом
                               пользователе отведено одинаковое и минимально возможное целое число байтов. При этом используют посимвольное кодирование
                               паролей, все символы кодируют одинаковым и минимально возможным количеством битов. Кроме собственно пароля, для каждого
                               пользователя в системе хранятся дополнительные сведения, для чего выделено целое число байтов; это число одно и то же для
                               всех пользователей. Для хранения сведений о 25 пользователях потребовалось 500 байт. Сколько байтов выделено для хранения
                               дополнительных сведений об одном пользователе? В ответе запишите только целое число — количество байтов.
                           </p>
                           <form method="POST">
                                <label for="var7_11">Ответ:</label><br>
                                <input type="text" name_11="var7_11"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 12</b> Тип № 12 <a href="/zad_12">Прототипы</a><br>
                                Исполнитель Редактор получает на вход строку цифр и преобразует её. Редактор может выполнять две команды,
                                в обеих командах v и w обозначают цепочки цифр.<br>
                                А) заменить (v, w).<br>
                                Эта команда заменяет в строке первое слева вхождение цепочки v на цепочку w.
                                Например, выполнение команды заменить (111, 27) преобразует строку 05111150 в строку 0527150.<br>
                                Если в строке нет вхождений цепочки v, то выполнение команды заменить (v, w) не меняет эту строку.<br>
                                Б) нашлось (v).<br>
                                Эта команда проверяет, встречается ли цепочка v в строке исполнителя Редактор.
                                Если она встречается, то команда возвращает логическое значение «истина», в
                                противном случае возвращает значение «ложь». Строка исполнителя при этом не изменяется.<br>
                                Какая строка получится в результате применения приведённой ниже программы к строке, состоящей из 99 единиц?<br>
                                НАЧАЛО<br>
                                ПОКА нашлось (111)<br>
                                ЕСЛИ нашлось (222)<br>
                                ТО заменить (222, 1)<br>
                                ИНАЧЕ заменить (111, 2)<br>
                                КОНЕЦ ЕСЛИ<br>
                                КОНЕЦ ПОКА<br>
                                КОНЕЦ

                           </p>
                           <form method="POST">
                                <label for="var7_12">Ответ:</label><br>
                                <input type="text" name_12="var7_12"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 13</b> Тип № 13 <a href="/zad_13">Прототипы</a><br>
                                В терминологии сетей TCP/IP маской сети называется двоичное число, определяющее, какая часть IP-адреса узла сети относится к адресу
                                сети, а какая — к адресу самого узла в этой сети. При этом в двоичном представлении маски сначала
                                (в старших разрядах) стоят единицы, а затем с некоторого разряда — нули. Обычно маска записывается по тем же правилам,
                                что и IP-адрес, — в виде четырёх байт, причём каждый байт записывается в виде десятичного числа.
                                Адрес сети получается в результате применения поразрядной конъюнкции к IP-адресу узла и маске.<br>
                                Например, если IP-адрес узла равен 231.32.255.131, а маска равна 255.255.240.0, то адрес сети равен 231.32.240.0.
                                Для узла с IP-адресом 218.159.208.24 адрес сети равен 218.159.192.0. Чему равно наибольшее возможное значение
                                третьего слева байта маски? Ответ запишите в виде десятичного числа.
                           </p>
                           <form method="POST">
                                <label for="var7_13">Ответ:</label><br>
                                <input type="text" name_13="var7_13"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 14</b> Тип № 14 <a href="/zad_14">Прототипы</a><br>
                                Значение выражения 125^5 + 25^9 − 30? записали в системе счисления с основанием 5.<br>
                                Сколько цифр 4 содержится в этой записи?
                           </p>
                           <form method="POST">
                                <label for="var7_14">Ответ:</label><br>
                                <input type="text" name_14="var7_14"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 15</b> Тип № 15 <a href="/zad_15">Прототипы</a><br>
                                Для какого наименьшего целого неотрицательного числа A выражение<br>
                                (x * y < A) ∨ (x < y) ∨ (x ≥ 12)<br>
                                тождественно истинно, то есть принимает значение 1 при любых целых неотрицательных x и y?
                           </p>
                           <form method="POST">
                                <label for="var7_15">Ответ:</label><br>
                                <input type="text" name_15="var7_15"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 16</b> Тип № 16 <a href="/zad_16">Прототипы</a><br>
                                Алгоритм вычисления значения функции F(n), где n — натуральное число, задан следующими соотношениями:<br>
                                F(n) = n + 1 при n ≤ 2;<br>
                                F(n) = F(n − 1) + 3 · F(n − 2) при n > 2.<br>
                                Чему равно значение функции F(4)? В ответе запишите только натуральное число.
                           </p>
                           <form method="POST">
                                <label for="var7_16">Ответ:</label><br>
                                <input type="text" name_16="var7_16"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 17</b> Тип № 17 <a href="/zad_17">Прототипы</a><br>
                                В файле содержится последовательность из 10000 целых положительных чисел. Каждое число не превышает 10000.
                                Определите и запишите в ответе сначала количество пар элементов последовательности, у которых разность элементов
                                кратна 60 и хотя бы один из элементов кратен 15, затем максимальную из разностей элементов таких пар. В данной
                                задаче под парой подразумевается два различных элемента последовательности. Порядок элементов в паре не важен.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=91281" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_17">Ответ:</label><br>
                                <input type="text" name="var7_17"><br>
                                <input type="text" name_17="var7_17_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 18</b> Тип № 18 <a href="/zad_18">Прототипы</a><br>
                                Дана последовательность вещественных чисел. Из неё необходимо выбрать несколько подряд идущих чисел так, чтобы каждое
                                следующее число было меньше предыдущего. Какую максимальную сумму могут иметь выбранные числа?<br>
                                В ответе запишите только целую часть максимально возможной суммы. Исходная последовательность записана в виде одного
                                столбца электронной таблицы.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=76811" style="text-align:center; display:block;" download>Загрузить</a>
                                <i>Пример входных данных</i>:
                                <img src="{{ url_for('static', filename='var7_18.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                                Для указанных входных максимально возможная сумма равна 10,4, в ответе надо записать число 10.
                           </p>
                           <form method="POST">
                                <label for="var7_18">Ответ:</label><br>
                                <input type="text" name_18="var7_18"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 19</b> Тип № 19 <a href="/zad_19">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45 камней.
                                Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче становится не менее 51.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу, в которой
                                будет 51 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 50.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника.
                                Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации, которая ему
                                может встретиться при различной игре противника.<br>
                                Известно, что Ваня выиграл своим первым ходом после неудачного
                                первого хода Пети. Укажите минимальное значение S, когда такая ситуация возможна.
                           </p>
                           <form method="POST">
                                <label for="var7_19">Ответ:</label><br>
                                <input type="text" name_19="var7_19"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 20</b> Тип № 20 <a href="/zad_20">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45
                                камней. Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче становится не менее 51.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу,
                                в которой будет 51 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 50.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах
                                противника. Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации,
                                которая ему может встретиться при различной игре противника.<br>
                                Найдите два таких значения S, при которых у Пети есть выигрышная стратегия,
                                причём одновременно выполняются два условия:<br>
                                — Петя не может выиграть за один ход;<br>
                                — Петя может выиграть своим вторым ходом независимо от того, как будет ходить Ваня.<br>
                                Найденные значения запишите в ответе в порядке возрастания без разделительных знаков.
                           </p>
                           <form method="POST">
                                <label for="var7_20">Ответ:</label><br>
                                <input type="text" name_20="var7_20"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 21</b> Тип № 21 <a href="/zad_21">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45 камней.
                                Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче становится не менее 51.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу,
                                в которой будет 51 или больше камней. В начальный момент в куче было S камней; 1 ≤ S ≤ 50.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при
                                любых ходах противника. Описать стратегию игрока — значит, описать, какой ход он должен
                                сделать в любой ситуации, которая ему может встретиться при различной игре противника.<br>
                                Найдите минимальное значение S, при котором одновременно выполняются два условия:<br>
                                — у Вани есть выигрышная стратегия, позволяющая ему выиграть первым или вторым ходом при любой игре Пети;<br>
                                — у Вани нет стратегии, которая позволит ему гарантированно выиграть первым ходом.
                           </p>
                           <form method="POST">
                                <label for="var7_21">Ответ:</label><br>
                                <input type="text" name_21="var7_21"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 22</b> Тип № 22 <a href="/zad_22">Прототипы</a><br>
                                В файле 22_21.xlsx содержится информация о совокупности N вычислительных процессов, которые могут выполняться
                                параллельно или последовательно. Будем говорить, что процесс B зависит от процесса A, если для выполнения
                                процесса B необходимы результаты выполнения процесса A. В этом случае процессы могут выполняться только последовательно.<br>
                                Информация о процессах представлена в файле в виде таблицы. В первом столбце таблицы указан идентификатор
                                процесса (ID), во втором столбце таблицы — время его выполнения в миллисекундах, в третьем столбце перечислены
                                с разделителем «;» ID процессов, от которых зависит данный процесс. Если процесс является независимым, то в таблице указано значение 0.<br>
                                Определите минимальное время, через которое завершится выполнение всей совокупности процессов,
                                при условии, что все независимые друг от друга процессы могут выполняться параллельно.<br>
                                Типовой пример организации данных в файле:<br><br>
                                <img src="{{ url_for('static', filename='var2_22.png') }}" alt="Схема дорог" style="max-width: 650px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br><br>
                                В данном случае независимые процессы 1 и 2 могут выполняться параллельно, при этом процесс 1 завершится через 4 мс, а процесс 2 — через
                                3 мс с момента старта. Процесс 3 может начаться только после завершения обоих процессов 1 и 2, то есть через 4 мс после старта.
                                Он длится 1 мс и закончится через 4 + 1 = 5 мс после старта. Выполнение процесса 4 может начаться только после завершения
                                процесса 3, то есть через 5 мс. Он длится 7 мс, так что минимальное время завершения всех процессов равно 5 + 7 = 12 мс.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=116505" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_22">Ответ:</label><br>
                                <input type="text" name_22="var7_22"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 23</b> Тип № 23 <a href="/zad_23">Прототипы</a><br>
                                Исполнитель РазДва преобразует число на экране. У исполнителя есть две команды, которым присвоены номера:<br>
                                1. Прибавить 1.<br>
                                2. Умножить на 2.<br>
                                Первая команда увеличивает число на экране на 1, вторая умножает его на 2.<br>
                                Программа для исполнителя РазДва — это последовательность команд.<br>
                                Сколько существует программ, которые преобразуют исходное число 2 в число
                                24 и при этом траектория вычислений содержит ровно одно из чисел 11 и 12?<br>
                                Траектория вычислений — это последовательность результатов выполнения всех команд программы.
                                Например, для программы 212 при исходном числе 4 траектория будет состоять из чисел 8, 9, 18.
                           </p>

                           <form method="POST">
                                <label for="var7_23">Ответ:</label><br>
                                <input type="text" name_23="var7_23"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 24</b> Тип № 24 <a href="/zad_24">Прототипы</a><br>
                                Текстовый файл содержит строки различной длины. Общий объём файла не превышает 1 Мбайт. Строки содержат только
                                заглавные буквы латинского алфавита (ABC…Z).<br>
                                Необходимо найти строку, содержащую наименьшее количество букв G (если таких строк несколько, надо взять
                                ту, которая находится в файле раньше), и определить, какая буква встречается в этой строке чаще всего.
                                Если таких букв несколько, надо взять ту, которая позже стоит в алфавите.<br>
                                Пример. Исходный файл:<br>
                                GIGA<br>
                                GABLAB<br>
                                AGAAA<br>
                                В этом примере в первой строке две буквы G, во второй и третьей — по одной.
                                Берём вторую строку, так как она находится в файле раньше. В этой строке чаще других
                                встречаются буквы A и B (по два раза), выбираем букву B, так как она позже стоит в алфавите.
                                В ответе для этого примера надо записать B.<br>
                                Для выполнения этого задания следует написать программу. Ниже приведён файл,
                                который необходимо обработать с помощью данного алгоритма.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=83826" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>

                           <form method="POST">
                                <label for="var7_24">Ответ:</label><br>
                                <input type="text" name_24="var7_24"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 25</b> Тип № 25 <a href="/zad_25">Прототипы</a><br>
                                Найдите все натуральные числа, принадлежащие отрезку [45 000 000; 50 000 000], у которых ровно пять
                                различных нечётных делителей (количество чётных делителей может быть любым). В ответе перечислите найденные числа в порядке возрастания.
                           </p>

                           <form method="POST">
                                <label for="var7_25">Ответ:</label><br>
                                <input type="text" name_25="var7_25" style="width: 100px;">
                                <input type="text" name_25_2="var7_25_2" style="width: 100px;"><br>
                                <input type="text" name_25_3="var7_25_3" style="width: 100px;">
                                <input type="text" name_25_4="var7_25_4" style="width: 100px;"><br>
                                <input type="text" name_25_5="var7_25_5" style="width: 100px;">
                                <input type="text" name_25_6="var7_25_6" style="width: 100px;"><br>
                                <input type="text" name_25_7="var7_25_7" style="width: 100px;">
                                <input type="text" name_25_8="var7_25_8" style="width: 100px;"><br>
                                <input type="text" name_25_9="var7_25_9" style="width: 100px;">
                                <input type="text" name_25_10="var7_25_10" style="width: 100px;">
                           </form>
                           <hr>    

                           <p>
                               <b>Задание 26</b> Тип № 26 <a href="/zad_26">Прототипы</a><br>
                                В текстовом файле записан набор натуральных чисел, не превышающих 10^9. Гарантируется, что все числа различны.
                                Необходимо определить, сколько в наборе таких пар чётных чисел, что их среднее арифметическое тоже присутствует в
                                файле, и чему равно наибольшее из средних арифметических таких пар.<br>
                                <b>Входные данные.</b><br>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=83828" style="text-align:center; display:block;" download>Загрузить</a>
                                Первая строка входного файла содержит целое число N — общее количество чисел в наборе. Каждая из следующих N строк содержит одно число.<br>
                                В ответе запишите два целых числа: сначала количество пар, затем наибольшее среднее арифметическое.<br>
                                <i>Пример входного файла:</i><br>
                                6<br>
                                3<br>
                                8<br>
                                14<br>
                                11<br>
                                2<br>
                                17 В данном случае есть две подходящие пары: 8 и 14 (среднее арифметическое 11), 14 и 2 (среднее арифметическое 8).
                                В ответе надо записать числа 2 и 11.
                           </p>

                           <form method="POST">
                                <label for="var6_26">Ответ:</label><br>
                                <input type="text" name_26="var7_26" style="width: 100px;">
                                <input type="text" name_26_2="var7_26_2" style="width: 100px;">
                           </form>
                           <hr>

                           <p>
                               <b>Задание 27</b> Тип № 27 <a href="/zad_27">Прототипы</a><br>
                                В текстовом файле записан набор пар натуральных чисел, не превышающих 10000. Необходимо выбрать из набора некоторые
                                пары так, чтобы второе число в каждой выбранной паре было нечётным, сумма бо́льших чисел во всех выбранных парах
                                была чётной, а сумма меньших — нечётной. Какую наибольшую сумму чисел во всех выбранных парах можно при этом получить?<br>
                                <b>Входные данные.</b>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=89423" style="text-align:center; display:block;" download>Файл A</a>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=89424" style="text-align:center; display:block;" download>Файл B</a>
                                Первая строка входного файла содержит целое число N — общее количество пар в наборе. Каждая из следующих N строк содержит пару чисел.<br>
                                <i>Пример входного файла:</i><br>
                                4<br>
                                5 3<br>
                                7 15<br>
                                7 14<br>
                                12 9 В данном случае есть три подходящие пары: (5, 3), (7, 15) и (12, 9). Пара (7, 14) не подходит,
                                так как в ней второе число чётное. Чтобы удовлетворить требования, надо взять пары (5, 3), (7, 15) и (12, 9).
                                Сумма бо́льших чисел в этом случае равна 32, сумма меньших равна 19. Общая сумма равна 51. В ответе надо указать число 51.<br>
                                Вам даны два входных файла (A и B), каждый из которых имеет описанную выше структуру.
                                В ответе укажите два числа: сначала значение искомой суммы для файла A, затем для файла B.
                           </p>

                           <form method="POST">
                                <label for="var7_27">Ответ:</label><br>
                                <input type="text" name_27="var7_27" style="width: 100px;">
                                <input type="text" name_27_2="var7_27_2" style="width: 100px;">
                           </form>
                           <hr>

                           <div id="outer">
                                <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="На главную"/>
                           </div>

                       </div>
                   </div>
               </body>
               </html>
            '''
    return render_template_string(html_content)


@app.route('/var_12')
def var_12():
    html_content = '''
               <!DOCTYPE html>
               <html lang="ru">
               <head>
                   <meta charset="UTF-8">
                   <meta name="viewport" content="width=device-width, initial-scale=1.0">
                   <meta name="description" content="ЕГЭ. Вариант 12">
                   <title>ЕГЭ. Вариант 12</title>
                   <link rel="stylesheet" href="2.css">

                   <style>
                   body {
                       font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
                       margin: 0;
                       padding: 0;
                       color: #444;
                       background: #f4f4f9;
                       line-height: 1.6;
                   }


                   header {
                       background: linear-gradient(#314455, #5085A5);
                       color: #fff;
                       text-align: center;
                       padding: 2rem 0;
                       box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                   }

                   header h1 {
                       margin: 0;
                       font-size: 2.5rem;
                       letter-spacing: 1px;
                   }


                   header p {
                       font-size: 1.2rem;
                       margin-top: 0.5rem;
                   }

                   nav {
                       text-align: center;
                       padding: 0.7rem 0;
                       position: sticky;
                       top: 0;
                       z-index: 1000;
                   }

                   nav a {
                       color: #000000;
                       text-decoration: none;
                       margin: 0 1rem;
                       font-size: 1.1rem;
                       transition: color 0.3s ease;
                   }

                   nav a:hover {
                       color: #DAA520;
                   }



                   .attraction {
                       background: #fff;
                       border-radius: 8px;
                       margin-bottom: 2rem;
                       overflow: hidden;
                       box-shadow: 0 4px 8px rgba(0, 0, 0, 0.1);
                       transition: transform 0.3s ease, box-shadow 0.3s ease;

                   }


                   .attraction h2 {
                       margin: 1rem 0 0.5rem;
                       font-size: 1.8rem;
                       color: #333;
                       text-align: center;
                   }

                   .attraction p {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 50px;

                   }

                   .attraction form {
                       margin: 0 26rem 1.5rem;
                       font-size: 0.9rem;
                       text-align: justify;
                       margin-top: 37px;

                   }


                   #outer
                   {
                       width:100%;
                       text-align: center;
                   }

                   .text-for-jobtype {
                     display: none;
                   }

                   #jt-webapp:checked~#t-webapp {
                     display: block;
                   }


               </style>
               </head>
               <body>
                   <header>
                       <h1>Вариант 12</h1>
                       <p>ЕГЭ. Информатика</p>
                   </header>

                   <div class="container">
                       <div class="attraction" id="var12">
                            <p>
                               <b>Задание 1</b> Тип № 1 <a href="/zad_1">Прототипы</a><br>
                               На рисунке справа схема дорог Н-ского района изображена в виде графа; в таблице слева содержатся сведения о протяжённости каждой из
                               этих дорог (в километрах).<br><br>
                               <img src="{{ url_for('static', filename='var6_1.png') }}" alt="Схема дорог" style="max-width: 600px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Так как таблицу и схему рисовали независимо друг от друга, то нумерация населённых пунктов в таблице никак не связана с буквенными
                               обозначениями на графе. Определите, какова длина дороги из пункта Г в пункт Ж. В ответе запишите целое число — так, как оно указано в таблице.
                            </p>
                            <form method="POST">
                                <label for="var6_1">Ответ:</label><br>
                                <input type="text" name_1="var6_1"><br>
                            </form>
                            <hr>

                            <p>
                               <b>Задание 2</b> Тип № 2 <a href="/zad_2">Прототипы</a><br>
                                Логическая функция F задаётся выражением ((w → ¬x) ≡ (z → y)) ∧ (y ∨ w).<br>
                                Дан частично заполненный фрагмент, содержащий неповторяющиеся строки таблицы истинности функции F.<br>
                                Определите, какому столбцу таблицы истинности соответствует каждая из переменных x, y, z, w.<br><br>
                               <img src="{{ url_for('static', filename='var7_2.png') }}" alt="Схема дорог" style="max-width: 620px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               В ответе напишите буквы x, y, z, w в том порядке, в котором идут соответствующие им столбцы (сначала буква, соответствующая
                               первому столбцу; затем буква, соответствующая второму столбцу, и т.д.). Буквы в ответе пишите подряд, никаких разделителей
                               между буквами ставить не нужно.
                           </p>
                           <form method="POST">
                                <label for="var7_2">Ответ:</label><br>
                                <input type="text" name_2="var7_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 3</b> Тип № 3 <a href="/zad_3">Прототипы</a><br>
                               В файле приведён фрагмент базы данных «Продукты» о поставках товаров в магазины районов города. База данных состоит из трёх таблиц.
                               <a href="https://inf-ege.sdamgia.ru/get_file?id=98723" style="text-align:center; display:block;" download>Загрузить</a>
                               Таблица «Движение товаров» содержит записи о поставках товаров в магазины города в первой декаде июня 2021 г. и о продаже
                               товаров в этот же период. Таблица «Товар» содержит данные о товарах. Таблица «Магазин» содержит адреса магазинов.<br>
                                На рисунке приведена схема базы данных, содержащая все поля каждой таблицы и связи между ними.<br>
                               <img src="{{ url_for('static', filename='var6_3.png') }}" alt="Схема дорог" style="max-width: 800px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br>
                               Используя информацию из приведённой базы данных, определите, сколько килограммов кофе всех видов поступило за указанный период
                               в магазины Октябрьского района.<br>
                           </p>

                           <form method="POST">
                                <label for="var7_3">Ответ:</label><br>
                                <input type="text" name_3="var7_3"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 4</b> Тип № 4 <a href="/zad_4">Прототипы</a><br>
                               По каналу связи передаются сообщения, содержащие только четыре буквы: М, О, Р, Е; для передачи используется двоичный код,
                               удовлетворяющий условию Фано. Для букв О, Р, Е используются такие кодовые слова: О — 111, Р — 0, Е — 100.<br>
                                Укажите кратчайшее кодовое слово для буквы М. Если таких кодов несколько, укажите код с наибольшим числовым значением.<br>
                                <b>Примечание.</b> Условие Фано означает, что ни одно кодовое слово не является началом другого кодового слова.
                           </p>

                           <form method="POST">
                                <label for="var7_4">Ответ:</label><br>
                                <input type="text" name_4="var7_4"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 5</b> Тип № 5 <a href="/zad_5">Прототипы</a><br>
                                Автомат обрабатывает натуральное число N по следующему алгоритму:<br>
                                1. Строится двоичная запись числа N без ведущих нулей.<br>
                                2. Если в полученной записи единиц больше, чем нулей, то справа
                                приписывается единица. Если нулей больше или нулей и единиц поровну, справа приписывается ноль.<br>
                                3. Полученное число переводится в десятичную запись и выводится на экран.<br>
                                Пример. Дано число N = 13. Алгоритм работает следующим образом.<br>
                                1. Двоичная запись числа N: 1101.<br>
                                2. В записи больше единиц, справа приписывается единица: 11011.<br>
                                3. На экран выводится десятичное значение полученного числа 27.<br>
                                Какое наименьшее число, превышающее 100, может получиться в результате работы автомата?
                           </p>

                           <form method="POST">
                                <label for="var7_5">Ответ:</label><br>
                                <input type="text" name_5="var7_5"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 6</b> Тип № 6 <a href="/zad_6">Прототипы</a><br>
                               Исполнитель Черепаха действует на плоскости с декартовой системой координат. В начальный момент Черепаха находится в начале
                               координат, её голова направлена вдоль положительного направления оси ординат, хвост опущен. При опущенном хвосте
                               Черепаха оставляет на поле след в виде линии. В каждый конкретный момент известно положение исполнителя и направление
                               его движения. У исполнителя существует две команды: Вперёд n (где n — целое число), вызывающая передвижение Черепахи
                               на n единиц в том направлении, куда указывает её голова, и Направо m (где m — целое число), вызывающая изменение
                               направления движения на m градусов по часовой стрелке. Запись <b>Повтори k [Команда1 Команда2 … КомандаS]</b> означает,
                               что последовательность из S команд повторится k раз. Черепахе был дан для исполнения следующий алгоритм:
                               <b>Повтори 12 [Направо 60 Вперёд 1 Направо 60 Вперёд 1 Направо 270]</b>.<br>
                                Определите, сколько точек с целочисленными координатами будут находиться внутри области, ограниченной линией,
                                заданной данным алгоритмом. Точки на линии учитывать не следует.
                           </p>
                           <form method="POST">
                                <label for="var7_6">Ответ:</label><br>
                                <input type="text" name_6="var7_6"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 7</b> Тип № 7 <a href="/zad_7">Прототипы</a><br>
                               Автоматическая фотокамера производит растровые изображения размером 1024 на 600 пикселей. При этом объём файла с изображением не может
                               превышать 300 Кбайт, упаковка данных не производится. Какое максимальное количество цветов можно использовать в палитре?
                           </p>
                           <form method="POST">
                                <label for="var7_7">Ответ:</label><br>
                                <input type="text" name_7="var7_7"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 8</b> Тип № 8 <a href="/zad_8">Прототипы</a><br>
                               Ольга составляет таблицу кодовых слов для передачи сообщений, каждому сообщению соответствует своё кодовое слово.
                               В качестве кодовых слов Ольга использует 4-буквенные слова, в которых есть только буквы A, B, C, D, X, Y.
                               При этом первая буква кодового слова — это буква X или Y, а далее в кодовом слове буквы X и Y не встречаются.
                               Сколько различных кодовых слов может использовать Ольга?
                           </p>
                           <form method="POST">
                                <label for="var7_8">Ответ:</label><br>
                                <input type="text" name_8="var7_8"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 9</b> Тип № 9 <a href="/zad_9">Прототипы</a><br>
                                В каждой строке электронной таблицы записаны шесть натуральных чисел. Определите количество строк таблицы,
                                содержащих числа, для которых одновременно выполнены все следующие условия:<br>
                                — максимальное число встречается в строке ровно один раз;<br>
                                — хотя бы одно число в строке повторяется более одного раза;<br>
                                — максимальное число в строке превышает среднее арифметическое всех остальных чисел этой строки более чем в три раза.<br>
                                В ответе запишите число — количество строк, для которых выполнены эти условия.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=134770" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_9">Ответ:</label><br>
                                <input type="text" name_9="var7_9"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 10</b> Тип № 10 <a href="/zad_10">Прототипы</a><br>
                                Определите, сколько раз в тексте произведения Н.В.Гоголя «Нос» встречается существительное «шерсть» в любом падеже.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=78926" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_10">Ответ:</label><br>
                                <input type="text" name_10="var7_10"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 11</b> Тип № 11 <a href="/zad_11">Прототипы</a><br>
                               При регистрации в компьютерной системе каждому пользователю выдаётся пароль, состоящий из 20 символов и содержащий только
                               заглавные буквы латинского алфавита — всего 26 возможных символов. В базе данных для хранения сведений о каждом
                               пользователе отведено одинаковое и минимально возможное целое число байтов. При этом используют посимвольное кодирование
                               паролей, все символы кодируют одинаковым и минимально возможным количеством битов. Кроме собственно пароля, для каждого
                               пользователя в системе хранятся дополнительные сведения, для чего выделено целое число байтов; это число одно и то же для
                               всех пользователей. Для хранения сведений о 25 пользователях потребовалось 500 байт. Сколько байтов выделено для хранения
                               дополнительных сведений об одном пользователе? В ответе запишите только целое число — количество байтов.
                           </p>
                           <form method="POST">
                                <label for="var7_11">Ответ:</label><br>
                                <input type="text" name_11="var7_11"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 12</b> Тип № 12 <a href="/zad_12">Прототипы</a><br>
                                Исполнитель Редактор получает на вход строку цифр и преобразует её. Редактор может выполнять две команды,
                                в обеих командах v и w обозначают цепочки цифр.<br>
                                А) заменить (v, w).<br>
                                Эта команда заменяет в строке первое слева вхождение цепочки v на цепочку w.
                                Например, выполнение команды заменить (111, 27) преобразует строку 05111150 в строку 0527150.<br>
                                Если в строке нет вхождений цепочки v, то выполнение команды заменить (v, w) не меняет эту строку.<br>
                                Б) нашлось (v).<br>
                                Эта команда проверяет, встречается ли цепочка v в строке исполнителя Редактор.
                                Если она встречается, то команда возвращает логическое значение «истина», в
                                противном случае возвращает значение «ложь». Строка исполнителя при этом не изменяется.<br>
                                Какая строка получится в результате применения приведённой ниже программы к строке, состоящей из 99 единиц?<br>
                                НАЧАЛО<br>
                                ПОКА нашлось (111)<br>
                                ЕСЛИ нашлось (222)<br>
                                ТО заменить (222, 1)<br>
                                ИНАЧЕ заменить (111, 2)<br>
                                КОНЕЦ ЕСЛИ<br>
                                КОНЕЦ ПОКА<br>
                                КОНЕЦ

                           </p>
                           <form method="POST">
                                <label for="var7_12">Ответ:</label><br>
                                <input type="text" name_12="var7_12"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 13</b> Тип № 13 <a href="/zad_13">Прототипы</a><br>
                                В терминологии сетей TCP/IP маской сети называется двоичное число, определяющее, какая часть IP-адреса узла сети относится к адресу
                                сети, а какая — к адресу самого узла в этой сети. При этом в двоичном представлении маски сначала
                                (в старших разрядах) стоят единицы, а затем с некоторого разряда — нули. Обычно маска записывается по тем же правилам,
                                что и IP-адрес, — в виде четырёх байт, причём каждый байт записывается в виде десятичного числа.
                                Адрес сети получается в результате применения поразрядной конъюнкции к IP-адресу узла и маске.<br>
                                Например, если IP-адрес узла равен 231.32.255.131, а маска равна 255.255.240.0, то адрес сети равен 231.32.240.0.
                                Для узла с IP-адресом 218.159.208.24 адрес сети равен 218.159.192.0. Чему равно наибольшее возможное значение
                                третьего слева байта маски? Ответ запишите в виде десятичного числа.
                           </p>
                           <form method="POST">
                                <label for="var7_13">Ответ:</label><br>
                                <input type="text" name_13="var7_13"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 14</b> Тип № 14 <a href="/zad_14">Прототипы</a><br>
                                Значение выражения 125^5 + 25^9 − 30? записали в системе счисления с основанием 5.<br>
                                Сколько цифр 4 содержится в этой записи?
                           </p>
                           <form method="POST">
                                <label for="var7_14">Ответ:</label><br>
                                <input type="text" name_14="var7_14"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 15</b> Тип № 15 <a href="/zad_15">Прототипы</a><br>
                                Для какого наименьшего целого неотрицательного числа A выражение<br>
                                (x * y < A) ∨ (x < y) ∨ (x ≥ 12)<br>
                                тождественно истинно, то есть принимает значение 1 при любых целых неотрицательных x и y?
                           </p>
                           <form method="POST">
                                <label for="var7_15">Ответ:</label><br>
                                <input type="text" name_15="var7_15"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 16</b> Тип № 16 <a href="/zad_16">Прототипы</a><br>
                                Алгоритм вычисления значения функции F(n), где n — натуральное число, задан следующими соотношениями:<br>
                                F(n) = n + 1 при n ≤ 2;<br>
                                F(n) = F(n − 1) + 3 · F(n − 2) при n > 2.<br>
                                Чему равно значение функции F(4)? В ответе запишите только натуральное число.
                           </p>
                           <form method="POST">
                                <label for="var7_16">Ответ:</label><br>
                                <input type="text" name_16="var7_16"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 17</b> Тип № 17 <a href="/zad_17">Прототипы</a><br>
                                В файле содержится последовательность из 10000 целых положительных чисел. Каждое число не превышает 10000.
                                Определите и запишите в ответе сначала количество пар элементов последовательности, у которых разность элементов
                                кратна 60 и хотя бы один из элементов кратен 15, затем максимальную из разностей элементов таких пар. В данной
                                задаче под парой подразумевается два различных элемента последовательности. Порядок элементов в паре не важен.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=91281" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_17">Ответ:</label><br>
                                <input type="text" name="var7_17"><br>
                                <input type="text" name_17="var7_17_2"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 18</b> Тип № 18 <a href="/zad_18">Прототипы</a><br>
                                Дана последовательность вещественных чисел. Из неё необходимо выбрать несколько подряд идущих чисел так, чтобы каждое
                                следующее число было меньше предыдущего. Какую максимальную сумму могут иметь выбранные числа?<br>
                                В ответе запишите только целую часть максимально возможной суммы. Исходная последовательность записана в виде одного
                                столбца электронной таблицы.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=76811" style="text-align:center; display:block;" download>Загрузить</a>
                                <i>Пример входных данных</i>:
                                <img src="{{ url_for('static', filename='var7_18.png') }}" alt="Схема дорог" style="max-width: 710px; display: block; margin: 10px 0; margin:0px auto 0px auto;">
                                Для указанных входных максимально возможная сумма равна 10,4, в ответе надо записать число 10.
                           </p>
                           <form method="POST">
                                <label for="var7_18">Ответ:</label><br>
                                <input type="text" name_18="var7_18"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 19</b> Тип № 19 <a href="/zad_19">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45 камней.
                                Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче становится не менее 51.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу, в которой
                                будет 51 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 50.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах противника.
                                Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации, которая ему
                                может встретиться при различной игре противника.<br>
                                Известно, что Ваня выиграл своим первым ходом после неудачного
                                первого хода Пети. Укажите минимальное значение S, когда такая ситуация возможна.
                           </p>
                           <form method="POST">
                                <label for="var7_19">Ответ:</label><br>
                                <input type="text" name_19="var7_19"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 20</b> Тип № 20 <a href="/zad_20">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45
                                камней. Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче становится не менее 51.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу,
                                в которой будет 51 или больше камней. В начальный момент в куче было S камней, 1 ≤ S ≤ 50.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при любых ходах
                                противника. Описать стратегию игрока — значит, описать, какой ход он должен сделать в любой ситуации,
                                которая ему может встретиться при различной игре противника.<br>
                                Найдите два таких значения S, при которых у Пети есть выигрышная стратегия,
                                причём одновременно выполняются два условия:<br>
                                — Петя не может выиграть за один ход;<br>
                                — Петя может выиграть своим вторым ходом независимо от того, как будет ходить Ваня.<br>
                                Найденные значения запишите в ответе в порядке возрастания без разделительных знаков.
                           </p>
                           <form method="POST">
                                <label for="var7_20">Ответ:</label><br>
                                <input type="text" name_20="var7_20"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 21</b> Тип № 21 <a href="/zad_21">Прототипы</a><br>
                                Два игрока, Петя и Ваня, играют в следующую игру. Перед игроками лежит куча камней. Игроки ходят по очереди,
                                первый ход делает Петя. За один ход игрок может добавить в кучу один или два камня или увеличить количество
                                камней в куче в три раза. Например, имея кучу из 15 камней, за один ход можно получить кучу из 16, 17 или 45 камней.
                                Для того чтобы делать ходы, у каждого игрока есть неограниченное количество камней.<br>
                                Игра завершается в тот момент, когда количество камней в куче становится не менее 51.
                                Победителем считается игрок, сделавший последний ход, то есть первым получивший кучу,
                                в которой будет 51 или больше камней. В начальный момент в куче было S камней; 1 ≤ S ≤ 50.<br>
                                Будем говорить, что игрок имеет выигрышную стратегию, если он может выиграть при
                                любых ходах противника. Описать стратегию игрока — значит, описать, какой ход он должен
                                сделать в любой ситуации, которая ему может встретиться при различной игре противника.<br>
                                Найдите минимальное значение S, при котором одновременно выполняются два условия:<br>
                                — у Вани есть выигрышная стратегия, позволяющая ему выиграть первым или вторым ходом при любой игре Пети;<br>
                                — у Вани нет стратегии, которая позволит ему гарантированно выиграть первым ходом.
                           </p>
                           <form method="POST">
                                <label for="var7_21">Ответ:</label><br>
                                <input type="text" name_21="var7_21"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 22</b> Тип № 22 <a href="/zad_22">Прототипы</a><br>
                                В файле 22_21.xlsx содержится информация о совокупности N вычислительных процессов, которые могут выполняться
                                параллельно или последовательно. Будем говорить, что процесс B зависит от процесса A, если для выполнения
                                процесса B необходимы результаты выполнения процесса A. В этом случае процессы могут выполняться только последовательно.<br>
                                Информация о процессах представлена в файле в виде таблицы. В первом столбце таблицы указан идентификатор
                                процесса (ID), во втором столбце таблицы — время его выполнения в миллисекундах, в третьем столбце перечислены
                                с разделителем «;» ID процессов, от которых зависит данный процесс. Если процесс является независимым, то в таблице указано значение 0.<br>
                                Определите минимальное время, через которое завершится выполнение всей совокупности процессов,
                                при условии, что все независимые друг от друга процессы могут выполняться параллельно.<br>
                                Типовой пример организации данных в файле:<br><br>
                                <img src="{{ url_for('static', filename='var2_22.png') }}" alt="Схема дорог" style="max-width: 650px; display: block; margin: 10px 0; margin:0px auto 0px auto;"><br><br>
                                В данном случае независимые процессы 1 и 2 могут выполняться параллельно, при этом процесс 1 завершится через 4 мс, а процесс 2 — через
                                3 мс с момента старта. Процесс 3 может начаться только после завершения обоих процессов 1 и 2, то есть через 4 мс после старта.
                                Он длится 1 мс и закончится через 4 + 1 = 5 мс после старта. Выполнение процесса 4 может начаться только после завершения
                                процесса 3, то есть через 5 мс. Он длится 7 мс, так что минимальное время завершения всех процессов равно 5 + 7 = 12 мс.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=116505" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>
                           <form method="POST">
                                <label for="var7_22">Ответ:</label><br>
                                <input type="text" name_22="var7_22"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 23</b> Тип № 23 <a href="/zad_23">Прототипы</a><br>
                                Исполнитель РазДва преобразует число на экране. У исполнителя есть две команды, которым присвоены номера:<br>
                                1. Прибавить 1.<br>
                                2. Умножить на 2.<br>
                                Первая команда увеличивает число на экране на 1, вторая умножает его на 2.<br>
                                Программа для исполнителя РазДва — это последовательность команд.<br>
                                Сколько существует программ, которые преобразуют исходное число 2 в число
                                24 и при этом траектория вычислений содержит ровно одно из чисел 11 и 12?<br>
                                Траектория вычислений — это последовательность результатов выполнения всех команд программы.
                                Например, для программы 212 при исходном числе 4 траектория будет состоять из чисел 8, 9, 18.
                           </p>

                           <form method="POST">
                                <label for="var7_23">Ответ:</label><br>
                                <input type="text" name_23="var7_23"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 24</b> Тип № 24 <a href="/zad_24">Прототипы</a><br>
                                Текстовый файл содержит строки различной длины. Общий объём файла не превышает 1 Мбайт. Строки содержат только
                                заглавные буквы латинского алфавита (ABC…Z).<br>
                                Необходимо найти строку, содержащую наименьшее количество букв G (если таких строк несколько, надо взять
                                ту, которая находится в файле раньше), и определить, какая буква встречается в этой строке чаще всего.
                                Если таких букв несколько, надо взять ту, которая позже стоит в алфавите.<br>
                                Пример. Исходный файл:<br>
                                GIGA<br>
                                GABLAB<br>
                                AGAAA<br>
                                В этом примере в первой строке две буквы G, во второй и третьей — по одной.
                                Берём вторую строку, так как она находится в файле раньше. В этой строке чаще других
                                встречаются буквы A и B (по два раза), выбираем букву B, так как она позже стоит в алфавите.
                                В ответе для этого примера надо записать B.<br>
                                Для выполнения этого задания следует написать программу. Ниже приведён файл,
                                который необходимо обработать с помощью данного алгоритма.
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=83826" style="text-align:center; display:block;" download>Загрузить</a>
                           </p>

                           <form method="POST">
                                <label for="var7_24">Ответ:</label><br>
                                <input type="text" name_24="var7_24"><br>
                           </form>
                           <hr>

                           <p>
                               <b>Задание 25</b> Тип № 25 <a href="/zad_25">Прототипы</a><br>
                                Найдите все натуральные числа, принадлежащие отрезку [45 000 000; 50 000 000], у которых ровно пять
                                различных нечётных делителей (количество чётных делителей может быть любым). В ответе перечислите найденные числа в порядке возрастания.
                           </p>

                           <form method="POST">
                                <label for="var7_25">Ответ:</label><br>
                                <input type="text" name_25="var7_25" style="width: 100px;">
                                <input type="text" name_25_2="var7_25_2" style="width: 100px;"><br>
                                <input type="text" name_25_3="var7_25_3" style="width: 100px;">
                                <input type="text" name_25_4="var7_25_4" style="width: 100px;"><br>
                                <input type="text" name_25_5="var7_25_5" style="width: 100px;">
                                <input type="text" name_25_6="var7_25_6" style="width: 100px;"><br>
                                <input type="text" name_25_7="var7_25_7" style="width: 100px;">
                                <input type="text" name_25_8="var7_25_8" style="width: 100px;"><br>
                                <input type="text" name_25_9="var7_25_9" style="width: 100px;">
                                <input type="text" name_25_10="var7_25_10" style="width: 100px;">
                           </form>
                           <hr>    

                           <p>
                               <b>Задание 26</b> Тип № 26 <a href="/zad_26">Прототипы</a><br>
                                В текстовом файле записан набор натуральных чисел, не превышающих 10^9. Гарантируется, что все числа различны.
                                Необходимо определить, сколько в наборе таких пар чётных чисел, что их среднее арифметическое тоже присутствует в
                                файле, и чему равно наибольшее из средних арифметических таких пар.<br>
                                <b>Входные данные.</b><br>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=83828" style="text-align:center; display:block;" download>Загрузить</a>
                                Первая строка входного файла содержит целое число N — общее количество чисел в наборе. Каждая из следующих N строк содержит одно число.<br>
                                В ответе запишите два целых числа: сначала количество пар, затем наибольшее среднее арифметическое.<br>
                                <i>Пример входного файла:</i><br>
                                6<br>
                                3<br>
                                8<br>
                                14<br>
                                11<br>
                                2<br>
                                17 В данном случае есть две подходящие пары: 8 и 14 (среднее арифметическое 11), 14 и 2 (среднее арифметическое 8).
                                В ответе надо записать числа 2 и 11.
                           </p>

                           <form method="POST">
                                <label for="var6_26">Ответ:</label><br>
                                <input type="text" name_26="var7_26" style="width: 100px;">
                                <input type="text" name_26_2="var7_26_2" style="width: 100px;">
                           </form>
                           <hr>

                           <p>
                               <b>Задание 27</b> Тип № 27 <a href="/zad_27">Прототипы</a><br>
                                В текстовом файле записан набор пар натуральных чисел, не превышающих 10000. Необходимо выбрать из набора некоторые
                                пары так, чтобы второе число в каждой выбранной паре было нечётным, сумма бо́льших чисел во всех выбранных парах
                                была чётной, а сумма меньших — нечётной. Какую наибольшую сумму чисел во всех выбранных парах можно при этом получить?<br>
                                <b>Входные данные.</b>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=89423" style="text-align:center; display:block;" download>Файл A</a>
                                <a href="https://inf-ege.sdamgia.ru/get_file?id=89424" style="text-align:center; display:block;" download>Файл B</a>
                                Первая строка входного файла содержит целое число N — общее количество пар в наборе. Каждая из следующих N строк содержит пару чисел.<br>
                                <i>Пример входного файла:</i><br>
                                4<br>
                                5 3<br>
                                7 15<br>
                                7 14<br>
                                12 9 В данном случае есть три подходящие пары: (5, 3), (7, 15) и (12, 9). Пара (7, 14) не подходит,
                                так как в ней второе число чётное. Чтобы удовлетворить требования, надо взять пары (5, 3), (7, 15) и (12, 9).
                                Сумма бо́льших чисел в этом случае равна 32, сумма меньших равна 19. Общая сумма равна 51. В ответе надо указать число 51.<br>
                                Вам даны два входных файла (A и B), каждый из которых имеет описанную выше структуру.
                                В ответе укажите два числа: сначала значение искомой суммы для файла A, затем для файла B.
                           </p>

                           <form method="POST">
                                <label for="var7_27">Ответ:</label><br>
                                <input type="text" name_27="var7_27" style="width: 100px;">
                                <input type="text" name_27_2="var7_27_2" style="width: 100px;">
                           </form>
                           <hr>

                           <div id="outer">
                                <input type="button" style="width: 200px; height: 35px; margin-bottom: 7px;" onclick="location.href='/resh_EGE';" value="На главную"/>
                           </div>

                       </div>
                   </div>
               </body>
               </html>
            '''
    return render_template_string(html_content)


if __name__ == "__main__":
    app.run()
