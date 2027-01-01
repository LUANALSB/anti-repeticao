# Anti-repetição

<p align="center"><img src="banner.webp?v=2" alt="Anti-repetição" width="900"></p>

Skill para agentes de IA que impede repetir o mesmo resultado após uma negativa do usuário.

O problema: o usuário diz "não gostei", o agente muda só o acabamento e entrega variação da mesma ideia, achando que evoluiu.

A trava:

1. **Inventário do reprovado** vira lista proibida da próxima tentativa.
2. **Troca de no mínimo 3 eixos** — metáfora, forma, cor, composição, fundo, abordagem.
3. **Três conceitos divergentes** de famílias diferentes, não uma variação.
4. **Conferência lado a lado** antes de entregar; se parecer "o mesmo com outra roupa", descarta sem mostrar.
5. **Declaração de troca** em uma linha: o que foi proibido e quais eixos mudaram.

Exceção: padrão já aprovado pelo usuário continua travado. A skill quebra o que foi reprovado, nunca o que foi aprovado.

## Conteúdo

```text
anti-repeticao/
├── SKILL.md
├── README.md
├── banner.webp
├── icone.webp
└── tests/
    └── test_skill.py
```

## Instalação

Copie a pasta `anti-repeticao/` para o diretório de skills reconhecido pelo seu agente, mantendo o nome da pasta igual ao campo `name` do frontmatter, e recarregue as skills.

## Teste local

```bash
python -m unittest discover -s tests -v
```
