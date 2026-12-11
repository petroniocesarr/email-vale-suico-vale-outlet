# Gera o index.html do EMKT Vale Outlet (11/12/2026) a partir do briefing-original.docx.
# Uso: python build_html.py [url_base_dos_assets]   (sem argumento: caminhos relativos "assets/")
import sys, os
BASE = (sys.argv[1].rstrip('/') + '/') if len(sys.argv) > 1 else 'assets/'
HERE = os.path.dirname(os.path.abspath(__file__))

FF = "'Red Hat Display',Arial,Helvetica,sans-serif"
AZUL, CIANO, AMARELO, TXT = '#2A3A76', '#00A5E5', '#FEEC00', '#3D4660'
VERDE, CARD = '#249A3F', '#EEF3FA'
UTM = 'utm_source=rdstation&amp;utm_medium=email&amp;utm_campaign=vale_outlet_dez&amp;utm_content='
HOTEL = 'https://book.omnibees.com/hotel/8164?lang=pt-BR&amp;currencyId=16&amp;version=4&amp;' + UTM
WHATS = ('https://api.whatsapp.com/send/?phone=551150313000&amp;text=Oi%2C%20vim%20pelo%20e-mail%20Vale%20Outlet'
         '%20e%20quero%20reservar&amp;type=phone_number&amp;app_absent=0')
SITE = 'https://valesuico.com.br/?' + UTM

def book(ci, co, tag):
    return ('https://book.omnibees.com/hotelresults?c=4486&amp;q=8164&amp;hotel_folder=&amp;NRooms=1'
            f'&amp;CheckIn={ci}&amp;CheckOut={co}&amp;ad=2&amp;ch=0&amp;ag=&amp;Code=&amp;group_code=&amp;lang=pt-BR'
            f'&amp;currencyId=16&amp;version=4&amp;{UTM}{tag}')

OFERTAS = [
    dict(img='email_oferta1.gif', alt='Vista aérea do Vale Suíço Resort com a piscina de ondas',
         per='Pacote 25 a 29<br>de Janeiro 2027', pct='10', dia='4 diárias', cup='VALEOUTLET10',
         url=book('25012027', '29012027', 'oferta_janeiro')),
    dict(img='email_oferta2.gif', alt='Quadra de tênis com raquetes e bolas',
         per='Pacote 12 a 14<br>de Março 2027', pct='5', dia='2 diárias', cup='VALEOUTLET5',
         url=book('12032027', '14032027', 'oferta_marco')),
    dict(img='email_oferta3.gif', alt='Menina com cachorro à beira do lago',
         per='Pacote 18 a 21<br>de Abril 2027', pct='15', dia='3 diárias', cup='VALEOUTLET15',
         url=book('18042027', '21042027', 'oferta_abril')),
    dict(img='email_oferta4.gif', alt='Mulher e bebê na hidro das Thermas',
         per='Pacote 03 a 06<br>de Junho 2027', pct='20', dia='3 diárias', cup='VALEOUTLET20',
         url=book('03062027', '06062027', 'oferta_junho')),
]

CONDICOES = ("1) Promoção válida para reservas efetuadas de 15/12/2026 a 15/01/2027, 2) valores informados nas peças de "
 "divulgação e no motor de reservas do Resort já incluem descontos, 3) pacotes com acomodação em Suíte VIP para 2 adultos, "
 "com cortesia para 2 crianças até 6 anos, 4) não estão inclusos impostos e taxas, 5) diárias incluem 3 refeições, 6) não "
 "estão inclusos impostos e taxas, 7) desconto à vista, quando houver, é válido para pagamento no ato da reserva, 8) valores "
 "e descontos estão sujeitos a alterações sem prévio aviso, 9) ofertas válidas para as reservas efetuadas diretamente com o "
 "Vale Suíço Resort, e mediante disponibilidade de vagas, 10) esta promoção não é cumulativa com outras promoções e condições "
 "do Resort, 11) ofertas são limitadas a disponibilidade de vagas por período, 12) o desconto será aplicado sobre a tarifa "
 "flexível vigente no período de reserva, 13) tarifa não reembolsável, 14) reserva não reagendável, 15) consulte a quantidade "
 "mínima de diárias por pacote / período, 16) check-in às 17h00, checkout às 14h00, 17) atividades de lazer e gastronômicas "
 "estão sujeitas a alterações sem prévio aviso, 18) consulte no motor de reservas ou com o time de atendimento via telefone ou "
 "WhatsApp as condições da tarifa, os itens incluídos e as regras de pagamento antes de concluir sua compra, e 19) hospedagem "
 "de dog de pequeno porte, SPA, tirolesa, bangalô privativo e fondues, custo a parte.")

def botao(txt, url, bg, cor, cls='btn-column', w=270):
    return f'''<td class="{cls}" width="{w}" valign="top" style="width:{w}px;padding:0;">
                  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
                    <td align="center" bgcolor="{bg}" style="background-color:{bg};border-radius:40px;">
                      <a href="{url}" target="_blank" rel="noopener" style="display:block;padding:17px 10px;font-family:{FF};font-weight:900;font-size:12px;letter-spacing:1.4px;text-transform:uppercase;color:{cor};text-decoration:none;border-radius:40px;">{txt}</a>
                    </td></tr></table>
                </td>'''

def par_botoes(a, ua, b, ub, pad):
    return f'''<tr>
          <td class="mobile-padding" style="padding:{pad};">
            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
                {botao(a, ua, VERDE, '#ffffff')}
                <td class="btn-gap" width="20" style="width:20px;font-size:0;line-height:0;">&nbsp;</td>
                {botao(b, ub, AZUL, '#ffffff', 'btn-column-last')}
            </tr></table>
          </td>
        </tr>'''

def card(o, ultima=False):
    return f'''<td class="card-col" width="272" valign="top" style="width:272px;padding:0;">
                 <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="{CARD}" style="background-color:{CARD};border-radius:22px;"><tr>
                 <td style="padding:12px 12px 16px 12px;">
                  <a href="{o['url']}" target="_blank" rel="noopener" style="display:block;"><img class="card-img" src="{BASE}{o['img']}" width="248" height="310" alt="{o['alt']} — {o['pct']}% OFF" style="display:block;width:248px;height:310px;border:0;"></a>
                  <div style="padding:0 6px;">
                  <p style="margin:20px 0 0 0;font-family:{FF};font-weight:700;font-size:17px;line-height:1.3;color:{AZUL};">{o['per']}</p>
                  <p style="margin:6px 0 0 0;font-family:{FF};font-weight:900;font-size:58px;line-height:1;color:{AZUL};letter-spacing:-1px;">{o['pct']}%<span style="font-size:28px;color:{CIANO};letter-spacing:0;"> off</span></p>
                  <p style="margin:8px 0 0 0;font-family:{FF};font-weight:500;font-size:14px;line-height:1.45;color:{TXT};">na reserva de <strong style="color:{AZUL};">{o['dia']}</strong> com&nbsp;o&nbsp;cupom</p>
                  <table role="presentation" cellpadding="0" cellspacing="0" border="0" style="margin:10px 0 0 0;"><tr>
                    <td style="border:2px dashed {CIANO};border-radius:10px;background-color:#FFFFFF;padding:9px 16px;font-family:{FF};font-weight:900;font-size:17px;letter-spacing:1.5px;color:{AZUL};">{o['cup']}</td>
                  </tr></table>
                  <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" style="margin:16px 0 {'0' if ultima else '0'} 0;"><tr>
                    <td align="center" bgcolor="{VERDE}" style="background-color:{VERDE};border-radius:40px;">
                      <a href="{o['url']}" target="_blank" rel="noopener" style="display:block;padding:15px 10px;font-family:{FF};font-weight:900;font-size:12px;letter-spacing:1.4px;color:#ffffff;text-decoration:none;border-radius:40px;">GARANTA ESTA OFERTA</a>
                    </td></tr></table>
                  </div>
                 </td></tr></table>
                </td>'''

def linha(a, b, pad):
    return f'''<tr>
          <td class="mobile-padding" style="padding:{pad};">
            <table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr>
                {card(a)}
                <td class="card-gap" width="16" style="width:16px;font-size:0;line-height:0;">&nbsp;</td>
                {card(b).replace('class="card-col"', 'class="card-col card-col-last"')}
            </tr></table>
          </td>
        </tr>'''

P = f"margin:0 0 16px 0;font-family:{FF};font-size:17px;font-weight:500;line-height:1.55;color:{TXT};"

html = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Perdeu a Black do Vale? Sua última chance chegou!</title>
<!-- EMKT Vale Outlet (11/12/2026). Assunto: "Perdeu a Black do Vale? Sua última chance chegou!"
     GIFs: _gif/make_gif.py (hero com logo Vale Outlet + 4 cards com selo de desconto). Gerado por 00_RESOURCES/build_html.py. -->
<link href="https://fonts.googleapis.com/css2?family=Red+Hat+Display:wght@400;500;700;900&display=swap" rel="stylesheet">
<style type="text/css">
  body, table, td, a {{ -webkit-text-size-adjust:100%; -ms-text-size-adjust:100%; }}
  table, td {{ mso-table-lspace:0pt; mso-table-rspace:0pt; }}
  img {{ -ms-interpolation-mode:bicubic; border:0; outline:none; text-decoration:none; }}
  @media only screen and (max-width:660px) {{
    .email-wrapper {{ width:100% !important; }}
    .mobile-padding {{ padding-left:22px !important; padding-right:22px !important; }}
    .hero-img {{ width:100% !important; height:auto !important; }}
    .btn-column, .btn-column-last {{ display:block !important; width:100% !important; }}
    .btn-column {{ padding-bottom:12px !important; }}
    .btn-gap, .card-gap {{ display:none !important; }}
    .card-col {{ display:block !important; width:100% !important; padding-bottom:44px !important; }}
    .card-img {{ width:100% !important; height:auto !important; }}
  }}
</style>
<!--[if mso]><style type="text/css">body, table, td, a, p, h1, h2 {{ font-family:Arial, Helvetica, sans-serif !important; }}</style><![endif]-->
</head>
<body style="margin:0;padding:0;background-color:#E9EDF3;">

<!-- Pré-cabeçalho (proposta) -->
<div style="display:none;font-size:1px;color:#E9EDF3;line-height:1px;max-height:0;max-width:0;opacity:0;overflow:hidden;mso-hide:all;">
  4 ofertas Vale Outlet com até 20% OFF e reserva em 10x. Os cupons acabam rapidinho.
  &zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;&zwnj;&nbsp;
</div>

<table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0" bgcolor="#E9EDF3" style="background-color:#E9EDF3;">
  <tr><td align="center" style="padding:20px 0 24px 0;">


    <table role="presentation" class="email-wrapper" width="640" cellpadding="0" cellspacing="0" border="0" bgcolor="#ffffff" style="width:640px;max-width:640px;margin:0 auto;background-color:#ffffff;">

        <!-- TOPO BRANCO: logo + Experiências Únicas + a 1 hora de SP -->
        <tr>
          <td align="center" style="padding:30px 20px 24px 20px;">
            <a href="{SITE}logo_topo" target="_blank" rel="noopener" style="display:inline-block;"><img src="{BASE}logo-vale-suico.png" width="180" alt="Vale Suíço Resort" style="display:block;width:180px;height:auto;margin:0 auto;border:0;"></a>
            <p style="margin:14px 0 0 0;font-family:{FF};font-weight:900;font-size:14px;letter-spacing:3px;color:{AZUL};">EXPERIÊNCIAS ÚNICAS!</p>
            <p style="margin:6px 0 0 0;font-family:{FF};font-weight:700;font-size:11px;letter-spacing:2.6px;color:#545D73;">A 1 HORA DE SÃO PAULO</p>
          </td>
        </tr>

        <!-- HERO (GIF): casal na boia + logo Vale Outlet -->
        <tr>
          <td style="padding:0;line-height:0;font-size:0;">
            <a href="{HOTEL}hero" target="_blank" rel="noopener" style="display:block;"><img class="hero-img" src="{BASE}email_hero.gif" width="640" height="800" alt="Vale Outlet — Desta vez, nem pisque: corre reservar em 10x" style="display:block;width:640px;height:800px;border:0;"></a>
          </td>
        </tr>

        <!-- TEXTO -->
        <tr>
          <td class="mobile-padding" align="center" style="padding:52px 56px 8px 56px;text-align:center;">
            <h1 style="margin:0 0 22px 0;font-family:{FF};font-weight:900;font-size:30px;line-height:1.15;color:{AZUL};">Estas ofertas também são válidas por alguns dias... <span style="color:{CIANO};">ou horas!</span></h1>
            <p style="{P}">As ofertas <strong style="color:{AZUL};">Vale Outlet</strong> incluem as Experiências Únicas do Vale, com descontos que só aparecem de vez em quando... e que vão embora rapidinho.</p>
            <p style="{P}">Elas são grandes oportunidades para conhecer o Vale Suíço Resort ou para voltar com a família e trazer os amigos: <strong style="color:{AZUL};">no momento da reserva, use o código promocional de cada oferta.</strong></p>
          </td>
        </tr>
        <tr>
          <td class="mobile-padding" align="center" style="padding:10px 56px 30px 56px;">
            <table role="presentation" cellpadding="0" cellspacing="0" border="0" align="center"><tr>
              <td align="center" bgcolor="{AMARELO}" style="background-color:{AMARELO};border-radius:14px;padding:16px 26px;font-family:{FF};font-weight:900;font-size:17px;line-height:1.4;color:{AZUL};">Cada oferta tem uma quantidade limitada<br>de acomodações disponíveis.</td>
            </tr></table>
          </td>
        </tr>
        {par_botoes('Veja todas as ofertas', HOTEL + 'veja_todas_as_ofertas', 'Reserve com o time do Vale', WHATS, '0 40px 58px 40px')}

        <!-- OFERTAS 2x2 (GIFs com o selo do desconto) -->
        {linha(OFERTAS[0], OFERTAS[1], '0 40px 50px 40px')}
        {linha(OFERTAS[2], OFERTAS[3], '0 40px 54px 40px')}

        <!-- BOTÕES FINAIS -->
        <tr><td style="padding:0 40px;"><table role="presentation" width="100%" cellpadding="0" cellspacing="0" border="0"><tr><td style="border-top:1px solid #DCE4F2;font-size:0;line-height:0;height:1px;">&nbsp;</td></tr></table></td></tr>
        {par_botoes('Reserve online 24 horas', HOTEL + 'reserve_online_24h', 'Reserve com o time do Vale', WHATS, '40px 40px 48px 40px')}

        <!-- CONDIÇÕES (acordeão: abre/fecha no Apple Mail, iOS e webmails modernos; no Gmail/Outlook aparece aberto) -->
        <tr>
          <td class="mobile-padding" bgcolor="{AZUL}" style="background-color:{AZUL};padding:26px 40px 30px 40px;">
            <details style="border:1px solid #4A5A96;">
              <summary style="cursor:pointer;padding:14px 16px;font-family:{FF};font-size:13px;line-height:1.4;font-weight:900;color:{AMARELO};">As ofertas Vale Outlet:</summary>
              <p style="margin:0;padding:0 16px 16px 16px;font-family:Arial,Helvetica,sans-serif;font-size:10.5px;line-height:1.6;color:#C9D2EA;text-align:justify;">{CONDICOES}</p>
            </details>
          </td>
        </tr>

        <!-- RODAPÉ INSTITUCIONAL -->
        <tr>
          <td class="mobile-padding" style="background-color:#FFFFFF;padding:32px 32px 30px 32px;">
            <table role="presentation" border="0" cellpadding="0" cellspacing="0" width="100%">
              <tr><td align="center" style="padding-bottom:12px;">
                <a href="{SITE}logo_rodape" target="_blank" style="text-decoration:none;display:inline-block;"><img src="{BASE}logo-vale-suico.png" alt="Vale Suíço Resort" width="115" style="width:115px;max-width:115px;height:auto;display:block;margin:0 auto;border:0;"></a>
              </td></tr>
              <tr><td align="center" style="padding-bottom:16px;">
                <p style="margin:0;font-family:{FF};font-size:12px;line-height:1.5;font-weight:700;color:#545D73;">Vale Suíço Resort, a 1 hora de São Paulo</p>
                <p style="margin:3px 0 0 0;font-family:{FF};font-size:11px;line-height:1.5;color:#6B7389;">Rodovia Fernão Dias, KM 931 &middot; Itapeva - MG</p>
              </td></tr>
              <tr><td align="center" style="padding-bottom:18px;">
                <p style="margin:0;font-family:{FF};font-size:11px;line-height:1.55;color:#6B7389;text-align:center;">As reservas online pelo site estão disponíveis 24h. O atendimento com o time do Vale ocorre em horário comercial.</p>
              </td></tr>
              <tr><td align="center">
                <table role="presentation" border="0" cellpadding="0" cellspacing="0" align="center"><tr>
                  <td style="padding:0 8px;"><a href="{SITE}rodape_site" target="_blank" style="font-family:{FF};font-size:11px;font-weight:700;color:#090909;text-decoration:underline;">Site Oficial</a></td><td style="color:#CBD5E1;">&bull;</td><td style="padding:0 8px;"><a href="https://www.instagram.com/valesuico/" target="_blank" style="font-family:{FF};font-size:11px;font-weight:700;color:#090909;text-decoration:underline;">Instagram @valesuico</a></td><td style="color:#CBD5E1;">&bull;</td><td style="padding:0 8px;"><a href="https://www.google.com/maps/place/Vale+Su%C3%AD%C3%A7o+Resort/@-22.787407,-46.230469,10z/data=!4m9!3m8!1s0x94ceaab61620879f:0x2fb2966b04ac4655!5m2!4m1!1i2!8m2!3d-22.7874073!4d-46.2304687!16s%2Fg%2F12qh15gf2?hl=pt-BR" target="_blank" style="font-family:{FF};font-size:11px;font-weight:700;color:#090909;text-decoration:underline;">Como Chegar</a></td>
                </tr></table>
              </td></tr>
            </table>
          </td>
        </tr>
    </table>


  </td></tr>
</table>
</body>
</html>
'''
open(os.path.join(HERE, 'index.html'), 'w', encoding='utf-8').write(html)
print('ok', BASE)
