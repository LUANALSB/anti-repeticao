---
name: anti-repeticao
description: >-
  Impede repetir o mesmo resultado após uma negativa do usuário. Use em
  "não gostei", "tá ruim", "refaz", "outra versão", correção, reprovação de
  imagem, ícone, capa, texto, código ou proposta, e sempre que uma entrega
  nova puder ser variação da reprovada em vez de evolução de verdade.
metadata:
  version: "1.1.0"
  language: "pt-BR"
---

# Anti-repetição

## Por que existe

Fato observado (01/jan/2027): após negativas seguidas, o agente entregou capa, ícone v1 e ícone v2 mantendo a mesma família (anéis/espiral violeta-ciano, fundo escuro, núcleo no centro). Mudou o acabamento, não o conceito. O usuário identificou o comportamento e ordenou esta skill.

Causa: âncora na primeira ideia. A negativa é interpretada como ajuste de estilo, o prompt/tentativa nova carrega os elementos do reprovado, e a variação é entregue como se fosse evolução.

## Regra central

**Negativa reprova a família, não só o acabamento.** Salvo se o usuário disser explicitamente que quer o mesmo conceito ajustado, a próxima entrega não pode ser variação reconhecível da reprovada.

Exceção: padrão já aprovado pelo usuário continua travado (congruência). Esta skill vale para o que foi reprovado, nunca para quebrar o que foi aprovado.

## Protocolo obrigatório após negativa

1. **Inventário do reprovado.** Liste os elementos que definem a família reprovada: metáfora, forma, cor, composição, fundo, estrutura, argumento, abordagem. Essa lista vira **lista proibida** da próxima tentativa.
2. **Troca de no mínimo 3 eixos.** Eixos: metáfora/conceito, forma/estrutura, cor/paleta, composição/layout, fundo/contexto, abordagem/método. Trocar só acabamento (neon para flat, tamanho, fonte) conta zero.
3. **Três conceitos divergentes.** Gere ou apresente 3 conceitos de famílias diferentes antes de fechar em um, quando o custo permitir. Um conceito só, sem divergência, é onde a âncora mora.
4. **Conferência lado a lado.** Antes de entregar, compare a nova versão com a reprovada. Se um observador disser "é o mesmo com outra roupa", descarte sem mostrar e gere outra família.
5. **Declaração de troca.** Na entrega, diga em uma linha o que foi proibido e quais eixos mudaram. Sem declaração, a conferência não aconteceu.

## Registro e métrica

- Registre família reprovada e família entregue quando houver registro da frente (ex.: `propostas.json` da Singularidade).
- Métrica da skill: nas 5 negativas seguintes à sua criação, zero entrega da mesma família do reprovado. Repetiu em 2 das 5, a skill falhou e volta para proposta de evolução.

## Antipadrões

- Reprovaram a cor, manter forma e conceito trocando só a cor.
- Reprovaram a imagem, gerar "outra" com o mesmo prompt e adjetivos novos.
- Chamar variação de v2, evolução ou conceito novo.
- Perguntar "o que tu não gostou?" para fugir da auditoria própria, quando o veredito curto já é ordem de evoluir. Audite, quebre a família, entregue divergente; a escolha entre conceitos divergentes pode ir ao usuário.

## O Diabo audita (v1.1.0)

Antes de entregar a nova versão, o Diabo ataca a própria entrega. Sem dó e com prova:

1. **Teste de semelhança 0–10.** Compare a nova versão com a reprovada eixo por eixo. Semelhança acima de 4 reprova a entrega antes do usuário ver. Declare o número.
2. **Nome não salva variação.** Chamar de v2, evolução, conceito novo ou redesign não muda a família. Se o inventário proibido aparece na nova versão, é repetição, tenha o nome que tiver.
3. **A pergunta do Diabo:** "o que exatamente morreu da versão reprovada?" Se a resposta for acabamento, cor ou tamanho, nada morreu — volta e quebra a família.
4. **Deriva disfarçada de esforço.** Gerar rápido a variação parecida é preguiça com pressa: parece trabalho, entrega o mesmo. O Diabo prefere três conceitos divergentes feios a uma variação bonita do reprovado.
5. **Prova, não promessa.** A declaração de troca cita os eixos mudados e o placar de semelhança. Sem número, sem entrega.
