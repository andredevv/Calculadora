# Calculadora Científica e de Folha de Pagamento (Python)

Primeira versão de teste em Python, com interface gráfica Kivy preparada para desktop e Android. O motor avalia apenas operações matemáticas permitidas (não usa `eval`).

## Recursos

### Calculadora científica
- Operações +, −, ×, ÷, potência (`^`), módulo e parênteses
- `sin`, `cos` e `tan` em graus; `sqrt`, `log` (base 10), `ln`, `exp`, `abs` e `fact`
- Constantes `pi` e `e`, porcentagem e apagar/limpar

### Folha de pagamento (CLT - Brasil)
- Salário base, horas extras (adicional 50%) e adicional noturno (25%)
- Descontos de INSS e IRRF (tabelas progressivas)
- Vale-transporte (até 6%)
- FGTS (depósito do empregador, 8% sobre o salário base)
- Custo total do empregador
- 13º salário (proporcional aos meses trabalhados)
- Férias + 1/3 constitucional

## Testes

Instale Python 3.10+ e execute na pasta do projeto:

```powershell
py -3 -m unittest -v
```

Todos os 23 testes passam.

## Abrir no computador

```powershell
py -3 -m pip install -r requirements.txt
py -3 main.py
```

## Gerar APK (Android)

### Opção 1: CI automática no GitHub Actions (recomendada)

O projeto já inclui o workflow em `.github/workflows/build-android.yml`. Ao enviar o código para um repositório no GitHub, o APK de depuração é gerado automaticamente em cada push e pull request.

Passos:
1. Crie um repositório no GitHub.
2. Envie a pasta do projeto para o repositório.
3. Acesse a aba **Actions** do repositório e execute o workflow "Build Android APK".
4. Baixe o APK gerado como artefato da execução.

### Opção 2: Google Colab

Envie/clone o projeto no Colab e execute em uma célula (a compilação pode levar vários minutos):

```bash
!pip install "buildozer==1.5.0" "cython<3"
!buildozer android debug
```

A configuração fixa `android.build_tools_version = 35.0.0`, evitando a solicitação da versão preview `38.0.0rc2`. Se o Colab já tiver cache antigo, remova o SDK baixado pelo Buildozer e tente novamente:

```bash
!rm -rf /root/.buildozer/android/platform/android-sdk
!buildozer android debug
```

Depois, baixe o APK pelo painel de arquivos do Colab, em `bin/`.

### Opção 3: Local (WSL2 / Linux)

O Buildozer é suportado principalmente em Linux. No Windows, use WSL2 com Ubuntu:

```bash
python3 -m pip install "buildozer==1.5.0" "cython<3"
buildozer android debug
```

O APK de depuração será criado em `bin/`. Para instalação no aparelho, habilite instalação de apps de fontes confiáveis e transfira o APK.

**Status do ambiente Windows:** o WSL/Ubuntu está instalado, mas o provisionamento travou neste computador. A compilação local do APK ainda depende de um ambiente Linux funcional (WSL reparado, VM Linux ou CI na nuvem via GitHub Actions).
