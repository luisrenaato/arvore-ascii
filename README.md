# 🎄 Árvore de Natal 3D em ASCII

Uma árvore de Natal 3D feita só de caracteres, girando em um SVG animado que funciona direto no README do GitHub, sem JavaScript e sem GIF.

<p align="center">
  <img src="arvore.svg" width="100%" alt="Árvore de Natal 3D em ASCII girando, feita de caracteres">
</p>

## ✨ Como funciona

A árvore é uma nuvem de partículas em 3D: copa em camadas, caule que surge primeiro, bolas com brilho, festão dourado em espiral, estrela no topo e presentes na base, tudo montando por etapas e girando 360° em 20 segundos. Ao redor, um cenário natalino também em ASCII: montanhas com neve, floresta de pinheiros, lua crescente, chão de neve e neve caindo.

O truque pra rodar liso no celular: os caracteres que giram compartilham animações CSS por "anel" (mesmo raio e mesma altura), mudando só o atraso da animação, que vira a fase da rotação. O cenário estático é fundido em poucas linhas de texto. Resultado: cerca de 1,4 mil elementos no arquivo inteiro, em vez de dezenas de milhares.

## 🛠️ Como gerar a sua

Requer Python 3 com NumPy:

```bash
pip install numpy
python3 arvore.py
```

Isso gera o `arvore.svg`. Pra colocar no seu perfil, suba o arquivo no repositório do seu usuário e referencie no README:

```html
<p align="center">
  <img src="arvore.svg" width="100%" alt="Árvore de Natal 3D em ASCII">
</p>
```

## 🎨 Personalizando

No topo do `arvore.py` dá pra ajustar a duração da volta, o tamanho da tela e as cores. O nome na faixa inferior é só trocar no final do arquivo.

Feito por [Luis Renato](https://github.com/luisrenaato) 👨🏻‍💻
