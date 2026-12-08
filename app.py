
from flask import Flask, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>NovaTech | Soluciones Digitales</title>

    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Segoe UI', sans-serif;
            scroll-behavior: smooth;
        }

        body {
            background: #f8fafc;
            color: #1e293b;
        }

        nav {
            display: flex;
            justify-content: space-between;
            align-items: center;
            padding: 20px 8%;
            background: white;
            box-shadow: 0 2px 10px #00000010;
            position: sticky;
            top: 0;
            z-index: 100;
        }

        .logo {
            font-size: 25px;
            font-weight: bold;
            color: #2563eb;
        }

        nav a {
            text-decoration: none;
            color: #334155;
            margin-left: 25px;
            font-weight: 500;
        }

        nav a:hover {
            color: #2563eb;
        }

        .hero {
            min-height: 550px;
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 70px 10%;
            background: linear-gradient(135deg, #eff6ff, #dbeafe);
            gap: 40px;
        }

        .hero-content {
            max-width: 600px;
        }

        .hero h1 {
            font-size: 52px;
            line-height: 1.15;
            margin-bottom: 25px;
        }

        .hero h1 span {
            color: #2563eb;
        }

        .hero p {
            font-size: 18px;
            color: #64748b;
            line-height: 1.7;
            margin-bottom: 30px;
        }

        .btn {
            display: inline-block;
            padding: 14px 28px;
            background: #2563eb;
            color: white;
            text-decoration: none;
            border-radius: 8px;
            font-weight: bold;
            transition: .3s;
        }

        .btn:hover {
            background: #1d4ed8;
            transform: translateY(-3px);
        }

        .hero-image {
            font-size: 150px;
            text-align: center;
        }

        section {
            padding: 80px 10%;
        }

        .section-title {
            text-align: center;
            margin-bottom: 45px;
        }

        .section-title h2 {
            font-size: 35px;
            margin-bottom: 12px;
        }

        .section-title p {
            color: #64748b;
        }

        .services {
            display: grid;
            grid-template-columns: repeat(3, 1fr);
            gap: 25px;
        }

        .card {
            background: white;
            padding: 35px 25px;
            border-radius: 15px;
            box-shadow: 0 5px 20px #00000008;
            transition: .3s;
        }

        .card:hover {
            transform: translateY(-8px);
            box-shadow: 0 10px 30px #00000015;
        }

        .card .icon {
            font-size: 40px;
            margin-bottom: 20px;
        }

        .card h3 {
            margin-bottom: 15px;
            font-size: 21px;
        }

        .card p {
            color: #64748b;
            line-height: 1.6;
        }

        .about {
            background: #1e293b;
            color: white;
            text-align: center;
        }

        .about h2 {
            font-size: 35px;
            margin-bottom: 20px;
        }

        .about p {
            max-width: 750px;
            margin: auto;
            line-height: 1.8;
            color: #cbd5e1;
        }

        .contact {
            text-align: center;
        }

        .contact p {
            color: #64748b;
            margin-bottom: 25px;
        }

        footer {
            background: #0f172a;
            color: #cbd5e1;
            text-align: center;
            padding: 25px;
        }

        @media (max-width: 768px) {
            nav {
                flex-direction: column;
                gap: 15px;
            }

            nav a {
                margin: 0 7px;
                font-size: 14px;
            }

            .hero {
                flex-direction: column;
                text-align: center;
                padding: 60px 7%;
            }

            .hero h1 {
                font-size: 38px;
            }

            .hero-image {
                font-size: 100px;
            }

            .services {
                grid-template-columns: 1fr;
            }
        }
    </style>
</head>

<body>

    <nav>
        <div class="logo">NovaTech.</div>

        <div>
            <a href="#inicio">Inicio</a>
            <a href="#servicios">Servicios</a>
            <a href="#nosotros">Nosotros</a>
            <a href="#contacto">Contacto</a>
        </div>
    </nav>

    <header class="hero" id="inicio">
        <div class="hero-content">
            <h1>Transformamos ideas en <span>soluciones digitales</span></h1>

            <p>
                Impulsamos tu negocio mediante tecnología,
                innovación y soluciones digitales diseñadas
                para alcanzar tus objetivos.
            </p>

            <a href="#servicios" class="btn">Conoce nuestros servicios</a>
        </div>

        <div class="hero-image">🚀</div>
    </header>

    <section id="servicios">
        <div class="section-title">
            <h2>Nuestros servicios</h2>
            <p>Soluciones tecnológicas para impulsar tu crecimiento.</p>
        </div>

        <div class="services">

            <div class="card">
                <div class="icon">💻</div>
                <h3>Desarrollo Web</h3>
                <p>
                    Creamos aplicaciones y sitios web modernos,
                    rápidos y adaptables a cualquier dispositivo.
                </p>
            </div>

            <div class="card">
                <div class="icon">📱</div>
                <h3>Aplicaciones Móviles</h3>
                <p>
                    Desarrollamos experiencias digitales
                    para conectar tu negocio con tus clientes.
                </p>
            </div>

            <div class="card">
                <div class="icon">☁️</div>
                <h3>Soluciones Cloud</h3>
                <p>
                    Implementamos infraestructura y servicios
                    tecnológicos escalables y seguros.
                </p>
            </div>

        </div>
    </section>

    <section class="about" id="nosotros">
        <h2>¿Quiénes somos?</h2>

        <p>
            Somos un equipo apasionado por la tecnología y la innovación.
            Nuestro objetivo es ayudar a las empresas a transformar
            sus procesos mediante herramientas digitales eficientes,
            modernas y accesibles.
        </p>
    </section>

    <section class="contact" id="contacto">
        <div class="section-title">
            <h2>¿Tienes un proyecto?</h2>
            <p>Estamos listos para ayudarte a hacerlo realidad.</p>
        </div>

        <a href="mailto:contacto@novatech.com" class="btn">
            Contáctanos
        </a>
    </section>

    <footer>
        <p>© 2026 NovaTech. Todos los derechos reservados.</p>
        <p>Desarrollado con Python + Flask</p>
    </footer>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
