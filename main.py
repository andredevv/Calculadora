"""Calculadora científica e de folha de pagamento multiplataforma com Kivy."""
from kivy.app import App
from kivy.core.window import Window
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView
from kivy.uix.textinput import TextInput
from calc_engine import calculate
from payroll import (calcular_folha, fgts_deposito, decimo_terceiro,
                     ferias_valor, hora_extra_valor, adicional_noturno_valor)


class CalculatorApp(App):
    def build(self):
        self.title = "Calculadora Científica"
        Window.clearcolor = (0.055, 0.075, 0.11, 1)

        root = BoxLayout(orientation="vertical", padding=dp(10), spacing=dp(8))

        # Título
        self.title_labels = [Label(
            text="CALCULADORA CIENTÍFICA", size_hint_y=None, height=dp(32),
            bold=True, color=(0.35, 0.82, 0.95, 1))]
        root.add_widget(self.title_labels[0])

        # Seletor de modo
        modo = BoxLayout(size_hint_y=None, height=dp(40), spacing=dp(8))
        self.btn_calc = Button(
            text="Científica", font_size=dp(16), bold=True,
            background_normal="", background_color=(0.07, 0.53, 0.68, 1), color=(1, 1, 1, 1))
        self.btn_folha = Button(
            text="Folha de Pagamento", font_size=dp(16), bold=True,
            background_normal="", background_color=(0.15, 0.2, 0.29, 1), color=(0.94, 0.97, 1, 1))
        self.btn_calc.bind(on_press=lambda *_: self.mostrar_cientifica())
        self.btn_folha.bind(on_press=lambda *_: self.mostrar_folha())
        modo.add_widget(self.btn_calc)
        modo.add_widget(self.btn_folha)
        root.add_widget(modo)

        # Área de conteúdo (empilhada; um de cada vez é exibido)
        self.conteudo = BoxLayout(orientation="vertical")
        root.add_widget(self.conteudo)

        self._construir_cientifica()
        self._construir_folha()
        self.mostrar_cientifica()

        return root

    # ------------------------------------------------------------------
    # Tela científica
    # ------------------------------------------------------------------
    def _construir_cientifica(self):
        self.tela_cientifica = BoxLayout(orientation="vertical", spacing=dp(8))
        self.display = TextInput(
            text="", hint_text="Digite uma expressão", multiline=False,
            font_size=dp(28), size_hint_y=None, height=dp(76), halign="right",
            background_color=(0.11, 0.14, 0.2, 1), foreground_color=(1, 1, 1, 1),
            cursor_color=(0.35, 0.82, 0.95, 1))
        self.tela_cientifica.add_widget(self.display)

        keys = [
            ["sin(", "cos(", "tan(", "sqrt("],
            ["log(", "ln(", "exp(", "fact("],
            ["7", "8", "9", "÷"],
            ["4", "5", "6", "×"],
            ["1", "2", "3", "−"],
            ["π", "0", ".", "+"],
            ["(", ")", "^", "⌫"],
            ["C", "e", "%", "="]]
        grid = GridLayout(cols=4, spacing=dp(7), size_hint_y=1)
        for row in keys:
            for key in row:
                button = Button(
                    text=key, font_size=dp(19), bold=True,
                    background_normal="", background_color=(0.15, 0.2, 0.29, 1),
                    color=(0.94, 0.97, 1, 1))
                if key == "=":
                    button.background_color = (0.07, 0.53, 0.68, 1)
                elif key in ("C", "⌫"):
                    button.background_color = (0.35, 0.2, 0.25, 1)
                button.bind(on_press=lambda _b, value=key: self.press_cientifica(value))
                grid.add_widget(button)
        self.tela_cientifica.add_widget(grid)
        self.tela_cientifica.add_widget(Label(
            text="Trigonometria em graus  •  × multiplicar  •  ^ potência",
            size_hint_y=None, height=dp(24), font_size=dp(12),
            color=(0.6, 0.68, 0.77, 1)))
        self.conteudo.add_widget(self.tela_cientifica)

    def press_cientifica(self, key):
        if key == "C":
            self.display.text = ""
        elif key == "⌫":
            self.display.text = self.display.text[:-1]
        elif key == "=":
            expression = (self.display.text
                          .replace("×", "*").replace("÷", "/")
                          .replace("−", "-").replace("π", "pi"))
            try:
                result = calculate(expression)
                self.display.text = (str(round(result, 10))
                                     if isinstance(result, float) else str(result))
            except Exception:
                self.display.text = "Erro"
        elif key == "%":
            self.display.text += "/100"
        else:
            self.display.text += key

    # ------------------------------------------------------------------
    # Tela de folha de pagamento
    # ------------------------------------------------------------------
    def _construir_folha(self):
        self.tela_folha = BoxLayout(orientation="vertical", spacing=dp(8))

        form = GridLayout(cols=2, spacing=dp(10), size_hint_y=None, height=dp(260))
        form.add_widget(Label(text="Salário base (R$)", font_size=dp(14),
                              color=(0.94, 0.97, 1, 1), halign="right"))
        self.ent_salario = TextInput(text="4000", multiline=False, font_size=dp(16),
                                     input_filter="float", halign="right")
        form.add_widget(self.ent_salario)

        form.add_widget(Label(text="Horas extras", font_size=dp(14),
                              color=(0.94, 0.97, 1, 1), halign="right"))
        self.ent_horas_extra = TextInput(text="0", multiline=False, font_size=dp(16),
                                         input_filter="int", halign="right")
        form.add_widget(self.ent_horas_extra)

        form.add_widget(Label(text="Horas noturnas", font_size=dp(14),
                              color=(0.94, 0.97, 1, 1), halign="right"))
        self.ent_horas_noturnas = TextInput(text="0", multiline=False, font_size=dp(16),
                                            input_filter="int", halign="right")
        form.add_widget(self.ent_horas_noturnas)

        form.add_widget(Label(text="Dependentes", font_size=dp(14),
                              color=(0.94, 0.97, 1, 1), halign="right"))
        self.ent_dependentes = TextInput(text="0", multiline=False, font_size=dp(16),
                                         input_filter="int", halign="right")
        form.add_widget(self.ent_dependentes)

        form.add_widget(Label(text="Vale-transporte", font_size=dp(14),
                              color=(0.94, 0.97, 1, 1), halign="right"))
        self.btn_vt = Button(text="Sim", font_size=dp(16), bold=True,
                             background_normal="", background_color=(0.07, 0.53, 0.68, 1),
                             color=(1, 1, 1, 1))
        self.vt_ativo = True
        self.btn_vt.bind(on_press=self._toggle_vt)
        form.add_widget(self.btn_vt)

        form.add_widget(Label(text="Meses trabalhados (13º)", font_size=dp(14),
                              color=(0.94, 0.97, 1, 1), halign="right"))
        self.ent_meses_13 = TextInput(text="12", multiline=False, font_size=dp(16),
                                      input_filter="int", halign="right")
        form.add_widget(self.ent_meses_13)

        self.tela_folha.add_widget(form)

        btn_calcular = Button(
            text="Calcular Folha", font_size=dp(18), bold=True, size_hint_y=None,
            height=dp(48), background_normal="",
            background_color=(0.07, 0.53, 0.68, 1), color=(1, 1, 1, 1))
        btn_calcular.bind(on_press=self._calcular_folha)
        self.tela_folha.add_widget(btn_calcular)

        self.result_folha = ScrollView(size_hint_y=1)
        self.labels_resultado = BoxLayout(orientation="vertical", spacing=dp(4), size_hint_y=None)
        self.labels_resultado.bind(minimum_height=self.labels_resultado.setter("height"))
        self.result_folha.add_widget(self.labels_resultado)
        self.tela_folha.add_widget(self.result_folha)

        self.tela_folha.add_widget(Label(
            text="Estimativa com base nas regras CLT (valores aproximados).",
            size_hint_y=None, height=dp(24), font_size=dp(12),
            color=(0.6, 0.68, 0.77, 1)))
        self.conteudo.add_widget(self.tela_folha)

    def _toggle_vt(self, _button):
        self.vt_ativo = not self.vt_ativo
        self.btn_vt.text = "Sim" if self.vt_ativo else "Não"
        self.btn_vt.background_color = (0.07, 0.53, 0.68, 1) if self.vt_ativo else (0.35, 0.2, 0.25, 1)

    def _ler_float(self, texto, padrao=0.0):
        try:
            return float(texto.replace(",", ".") or 0)
        except ValueError:
            return padrao

    def _ler_int(self, texto, padrao=0):
        try:
            return int(texto or 0)
        except ValueError:
            return padrao

    def _calcular_folha(self, _button):
        salario = self._ler_float(self.ent_salario.text, 0)
        horas_extra = self._ler_int(self.ent_horas_extra.text, 0)
        horas_noturnas = self._ler_int(self.ent_horas_noturnas.text, 0)
        dependentes = self._ler_int(self.ent_dependentes.text, 0)
        meses_13 = self._ler_int(self.ent_meses_13.text, 12)

        try:
            folha = calcular_folha(
                salario, horas_extra=horas_extra, horas_noturnas=horas_noturnas,
                dependentes=dependentes, vale_transporte=self.vt_ativo)
            decimo = decimo_terceiro(salario, meses_13)
            ferias = ferias_valor(salario)

            linhas = [
                f"Salário base:        R$ {folha.salario_base:,.2f}",
                f"Horas extras:        R$ {hora_extra_valor(salario, horas_extra):,.2f}",
                f"Adicional noturno:   R$ {adicional_noturno_valor(salario, horas_noturnas):,.2f}",
                f"Bruto total:         R$ {folha.bruto:,.2f}",
                f"INSS:               -R$ {folha.inss:,.2f}",
                f"IRRF:                -R$ {folha.irrf:,.2f}",
                f"Vale-transporte:     -R$ {folha.vale_transporte:,.2f}",
                f"Salário líquido:     R$ {folha.liquido:,.2f}",
                f"FGTS (empregador):   R$ {folha.fgts:,.2f}",
                f"Custo empregador:    R$ {folha.custo_empregador:,.2f}",
                f"13º salário ({meses_13}m): R$ {decimo:,.2f}",
                f"Férias + 1/3:        R$ {ferias:,.2f}",
            ]
        except ValueError as exc:
            linhas = [f"Erro: {exc}"]

        self.labels_resultado.clear_widgets()
        for linha in linhas:
            self.labels_resultado.add_widget(Label(
                text=linha, font_size=dp(15), size_hint_y=None, height=dp(26),
                color=(0.94, 0.97, 1, 1), halign="left"))
        self.labels_resultado.height = sum(26 for _ in linhas) + 4 * (len(linhas) - 1)

    # ------------------------------------------------------------------
    # Navegação entre telas
    # ------------------------------------------------------------------
    def mostrar_cientifica(self):
        self.tela_cientifica.opacity = 1
        self.tela_cientifica.disabled = False
        self.tela_folha.opacity = 0
        self.tela_folha.disabled = True
        self.btn_calc.background_color = (0.07, 0.53, 0.68, 1)
        self.btn_folha.background_color = (0.15, 0.2, 0.29, 1)
        self._set_titulo("CALCULADORA CIENTÍFICA")

    def mostrar_folha(self):
        self.tela_cientifica.opacity = 0
        self.tela_cientifica.disabled = True
        self.tela_folha.opacity = 1
        self.tela_folha.disabled = False
        self.btn_calc.background_color = (0.15, 0.2, 0.29, 1)
        self.btn_folha.background_color = (0.07, 0.53, 0.68, 1)
        self._set_titulo("FOLHA DE PAGAMENTO")

    def _set_titulo(self, texto):
        self.title_labels[0].text = texto


if __name__ == "__main__":
    CalculatorApp().run()
