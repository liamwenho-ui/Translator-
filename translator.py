import flet as ft

def main(page: ft.Page):
    page.title = "Quote Translator"
    page.window.width = 520
    page.window.height = 420

    
    quotes = {
        "English": "To those who do not possess a second weapon… Are not qualified to call themselves assassins!!",
        "Spanish": "Aquellos que no poseen una segunda arma no están calificados para llamarse asesinos.",
        "French": "Ceux qui ne possèdent pas une seconde arme ne sont pas qualifiés pour se dire assassins."
    }

    quote_text = ft.Text(
        value=quotes["English"],
        size=18,
        text_align="center"
    )

    def change_language(e):
        quote_text.value = quotes[radio_group.value]
        page.update()

    radio_group = ft.RadioGroup(
        value="English",
        on_change=change_language,
        content=ft.Column([
            ft.Radio(value="English", label="English"),
            ft.Radio(value="Spanish", label="Spanish"),
            ft.Radio(value="French", label="French"),
        ])
    )

    page.add(
        ft.Column(
            [
                ft.Text("Quote Translator", size=24, weight="bold"),
                quote_text,
                radio_group
            ],
            alignment="center",
            horizontal_alignment="center"
        )
    )

ft.app(target=main)