# PPM - Extension System starter

Este projeto demonstra o carregamento automático de extensões `.ppmextension`.

## Executar durante o desenvolvimento

Na pasta do projeto:

```bash
python main.py
```

Comandos:
- `/help` lista os comandos.
- `/quit` encerra o PPM.
- `!hello` executa a extensão de exemplo.
- `!calculate` executa a calculadora de exemplo.

## Criar uma extensão

Crie um arquivo com a extensão `.ppmextension` dentro da pasta `extensions`.

Exemplo `extensions/minha_extensao.ppmextension`:

```python
def meu_comando():
    print("Minha extensão está funcionando!")


def register(commands):
    commands["meu-comando"] = meu_comando
```

A função `register(commands)` é obrigatória. O dicionário recebido deve ser preenchido com nomes de comandos e funções.

Os nomes aceitam letras, números, `_` e `-`. Não podem repetir comandos internos ou comandos de outra extensão.

O PPM carrega as extensões na inicialização. Reinicie o programa depois de adicionar ou alterar uma extensão.

## Gerar o executável no Windows

1. Instale o PyInstaller:

```bash
py -m pip install pyinstaller
```

2. Execute `build.bat` com duplo clique, ou pelo terminal:

```bat
build.bat
```

3. O resultado ficará em:

```text
dist/
└── PPM/
    ├── PPM.exe
    ├── _internal/
    └── extensions/
        ├── hello.ppmextension
        └── calculator.ppmextension
```

**Importante:** este modelo usa `--onedir`. A pasta `extensions` fica externa, ao lado do executável, e o `build.bat` copia os arquivos `.ppmextension` para a distribuição. Para distribuir o programa, envie a pasta `dist/PPM` inteira, não apenas o `PPM.exe`.

Se alguém apagar ou não receber a pasta `extensions`, o PPM cria uma pasta vazia automaticamente. As extensões de exemplo, porém, não estarão disponíveis até serem copiadas de volta.

## Segurança

Arquivos `.ppmextension` são código Python executável. Uma extensão pode fazer praticamente tudo que o usuário que executa o PPM pode fazer. Instale apenas extensões de fontes confiáveis. O carregador não é uma sandbox.
