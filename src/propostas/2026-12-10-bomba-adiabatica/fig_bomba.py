# Figura para acrescentar a FIGS em exer/figs.py ao publicar (chave "bomba").
def bomba():
    return ('<svg viewBox="0 0 480 300" xmlns="http://www.w3.org/2000/svg" font-family="Arial,Helvetica,sans-serif">'
            '<rect width="480" height="300" fill="#0f2742"/>'
            '<line x1="40" y1="190" x2="190" y2="190" stroke="#9fc3ff" stroke-width="10"/>'
            '<line x1="290" y1="110" x2="440" y2="110" stroke="#9fc3ff" stroke-width="10"/>'
            '<circle cx="240" cy="150" r="62" fill="#163d6b" stroke="#f28c28" stroke-width="5"/>'
            '<path d="M240 150 L205 120 M240 150 L275 120 M240 150 L240 195" stroke="#f9a24b" stroke-width="6" stroke-linecap="round"/>'
            '<polygon points="430,98 452,110 430,122" fill="#9fc3ff"/>'
            '<text x="40" y="225" fill="#fff" font-size="17">1: líquido saturado</text><text x="40" y="247" fill="#c9d6e6" font-size="16">10 kPa · 10 kg/s</text>'
            '<text x="300" y="85" fill="#fff" font-size="17">2: 5 MPa</text>'
            '<text x="240" y="245" fill="#f9a24b" font-size="16" text-anchor="middle">η = 85%</text>'
            '<text x="240" y="40" fill="#c9d6e6" font-size="15" text-anchor="middle">bomba adiabática</text></svg>')
