import flet as ft

def main(page: ft.Page):
    # Variável com a imagem certa
    imagem_correta = "Dybala"
    page.bgcolor = "#3C30ED"
    
    # Texto para feedback
    mensagem = ft.Text(
        f"Qual é o {imagem_correta}",
        text_align=ft.TextAlign.CENTER,
        size=20,
        height=50
    )

    # Função Jogar
    def jogar(e):
        imagem_selecionada = e.control.content.value
        if imagem_selecionada == imagem_correta:
            e.control.bgcolor = ft.Colors.GREEN_200
            e.control.image.opacity = 0.3
            e.control.content.value = "👌"
            e.control.content.size = 40
            mensagem.value = "Parabéns! Você acertou."
        else:
            e.control.bgcolor = ft.Colors.RED_200
            e.control.image.opacity = 0.3
            e.control.content.value = "🤦‍♂️"
            e.control.content.size = 40
            mensagem.value = f"Ops! Não é o {imagem_correta}. Tente de novo."
        
        container_cr7.on_click = None
        container_dybala.on_click = None
        container_neymar.on_click = None


        btn_jogar_novamente.visible = True

        page.update()
    
    # Função Jogar Novamente
    def jogar_novamente(e):
        btn_jogar_novamente.visible = False
        mensagem.value = f"Clique no {imagem_correta}"

        container_cr7.image.opacity = 1.0
        container_cr7.on_click = jogar
        container_cr7.content.size = 0
        container_cr7.content.value = "Cr7"

        container_dybala.image.opacity = 1.0
        container_dybala.on_click = jogar
        container_dybala.content.size = 0
        container_dybala.content.value = "Dybala"

        container_neymar.image.opacity = 1.0
        container_neymar.on_click = jogar
        container_neymar.content.size = 0
        container_neymar.content.value = "Neymar"
        
        page.update()

    # Container cr7
    container_cr7 = ft.Container(
        content=ft.Text(
            "Cr7",
            size=0
        ),
        image=ft.DecorationImage(
            src="imagens/cr7.jpg",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar
    )

    # Container DYBALA
    container_dybala = ft.Container(
        content=ft.Text(
            "Dybala",
            size=0
        ),
        image=ft.DecorationImage(
            src="imagens/dybala.jpg",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar
    )

    # Botão "Jogar Novamente"
    btn_jogar_novamente = ft.Button(
        "Jogar Novamente",
        visible=False,
        on_click=jogar_novamente
    )

    # Container Neymar
    container_neymar = ft.Container(
        content=ft.Text(
            "Neymar",
            size=0
        ),
        image=ft.DecorationImage(
            src="imagens/download.jpg",
            fit=ft.BoxFit.COVER
        ),
        width=120,
        height=120,
        margin=10,
        bgcolor=ft.Colors.GREY_200,
        border_radius=10,
        alignment=ft.Alignment(0, 0),
        ink=True,
        on_click=jogar
    )

    # Botão "Jogar Novamente"
    btn_jogar_novamente = ft.Button(
        "Jogar Novamente",
        visible=False,
        on_click=jogar_novamente
    )


    page.add(
        ft.Column(
            [
                ft.Text(
                    "Selecione a imagem certa",
                    size=24,
                    weight="bold"
                ),
                mensagem,
                ft.Row(
                    [
                        container_cr7,
                        container_dybala,
                        container_neymar
                    
                    ],
                    alignment=ft.MainAxisAlignment.CENTER
                ),
                btn_jogar_novamente
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=20
        )
    )

ft.run(main)