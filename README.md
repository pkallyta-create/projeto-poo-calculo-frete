# Sistema de Cálculo de Frete — Python e POO

## 1. Sobre o projeto

Este projeto foi desenvolvido como atividade acadêmica da disciplina de Programação Orientada a Objetos (POO), utilizando a linguagem Python.

O objetivo é desenvolver um sistema capaz de calcular o valor do frete de uma loja, considerando o peso do pedido e diferentes modalidades de entrega.

Para solucionar esse problema, foi utilizado o Design Pattern Strategy, permitindo separar as regras de cálculo e facilitar futuras implementações.

## 2. Problema identificado

Uma loja oferece diferentes modalidades de entrega, sendo que cada modalidade possui sua própria regra de cobrança.

Realizar esses cálculos manualmente pode gerar erros. Por isso, foi desenvolvido um sistema que automatiza esse processo e permite acrescentar novas modalidades de entrega.

## 3. Tecnologias utilizadas

- Python
- Programação Orientada a Objetos (POO)
- Design Pattern Strategy
- Biblioteca ABC — Abstract Base Classes
- UML — Unified Modeling Language
- Visual Studio Code
- GitHub

## 4. Por que utilizar Python?

A linguagem Python foi escolhida por apresentar uma sintaxe simples, de fácil compreensão e manutenção, além de oferecer suporte à Programação Orientada a Objetos.

A biblioteca nativa abc permite trabalhar com classes e métodos abstratos, facilitando a implementação do padrão Strategy.

## 5. Estrutura e explicação do código

O sistema foi dividido em quatro classes, cada uma com uma responsabilidade específica.

### Classe ModalidadeFrete

É uma classe abstrata responsável por estabelecer um padrão para todas as modalidades de entrega.

O decorador @abstractmethod determina que as subclasses concretas precisam implementar o método calcular().

Essa estrutura representa o conceito de abstração.

### Classe FreteNormal

Herda da classe ModalidadeFrete e implementa sua própria regra de cálculo.

A fórmula é composta por uma taxa fixa de R$ 5,00, acrescentando R$ 2,00 por quilograma.

**Fórmula:** 5 + (2 × peso)

### Classe FreteExpresso

Também herda da classe ModalidadeFrete, porém utiliza uma regra de cálculo diferente.

A fórmula é composta por uma taxa fixa de R$ 10,00, acrescentando R$ 4,00 por quilograma.

**Fórmula:** 10 + (4 × peso)

### Classe Pedido

Responsável por receber, validar e armazenar o peso do pedido.

O método __init__ inicializa o objeto e verifica se o peso informado é válido.

Caso o peso seja menor ou igual a zero, o programa gera uma exceção ValueError.

O atributo _peso_kg armazena o peso do pedido como um atributo de uso interno.

O método calcular_frete() recebe a modalidade e delega a responsabilidade do cálculo para a estratégia correspondente.

## 6. Design Pattern Strategy

O Strategy é um padrão de projeto comportamental que permite utilizar diferentes algoritmos para solucionar um mesmo problema.

Neste projeto, cada modalidade de frete possui sua própria classe e sua própria regra de cálculo.

| Classe | Responsabilidade no Strategy |
|---|---|
| Pedido | Contexto |
| ModalidadeFrete | Estratégia abstrata |
| FreteNormal | Estratégia concreta |
| FreteExpresso | Estratégia concreta |

A principal aplicação desse padrão ocorre no método calcular_frete(), que delega o cálculo para a modalidade recebida.

Essa estrutura permite adicionar novas modalidades sem modificar a classe Pedido.

## 7. Os quatro pilares da POO

| Pilar | Aplicação no código |
|---|---|
| Abstração | Classe abstrata ModalidadeFrete. |
| Encapsulamento | Atributo interno _peso_kg. |
| Herança | Classes FreteNormal e FreteExpresso herdam de ModalidadeFrete. |
| Polimorfismo | O método calcular() executa diferentes comportamentos conforme a modalidade recebida. |

## 8. Diagrama UML

O diagrama UML representa visualmente a estrutura do sistema, mostrando as classes, os atributos, os métodos e seus relacionamentos.

A classe Pedido possui uma relação de dependência com ModalidadeFrete.

As classes FreteNormal e FreteExpresso possuem uma relação de herança com ModalidadeFrete.

Essa representação facilita a compreensão da arquitetura e da aplicação do padrão Strategy.

## 9. Funcionamento do sistema

1. O programa cria um objeto da classe Pedido.
2. O peso informado é recebido e validado.
3. O peso é armazenado no atributo interno.
4. A modalidade de entrega é passada como parâmetro.
5. A classe Pedido delega o cálculo para a estratégia.
6. A estratégia executa sua fórmula.
7. O resultado é apresentado no terminal.

## 10. Resultados obtidos

Para um pedido com peso de 3 kg:

| Modalidade | Cálculo | Resultado |
|---|---|---|
| Frete normal | 5 + (2 × 3) | R$ 11,00 |
| Frete expresso | 10 + (4 × 3) | R$ 22,00 |

Os valores utilizados são fictícios e possuem finalidade acadêmica.

## 11. Como executar o projeto

Para executar o sistema, é necessário possuir o Python instalado no computador.

1. Abra o Visual Studio Code.
2. Crie um arquivo chamado main.py.
3. Copie o código disponível ao final desta documentação.
4. Salve o arquivo.
5. Abra o terminal e execute:

```bash
python main.py
```

Não é necessário instalar bibliotecas externas, pois abc faz parte da biblioteca padrão do Python.

## 12. Melhorias futuras

- Adicionar a modalidade de frete econômico.
- Permitir a entrada de peso pelo teclado.
- Criar uma interface gráfica.
- Implementar cálculos considerando a distância.
- Integrar o sistema com uma loja virtual.
- Desenvolver testes automatizados.

## 13. Conclusão

O desenvolvimento deste projeto permitiu aplicar os conceitos de Programação Orientada a Objetos na resolução de um problema cotidiano.

A utilização do padrão Strategy contribuiu para a separação das responsabilidades, organização do código e facilidade de manutenção.

O sistema demonstra como os padrões de projeto podem auxiliar no desenvolvimento de soluções flexíveis, organizadas e preparadas para futuras expansões.

## 14. Código-fonte completo

```python
from abc import ABC, abstractmethod


# Classe abstrata que define o padrão das modalidades
class ModalidadeFrete(ABC):

    @abstractmethod
    def calcular(self, peso_kg):
        pass


# Estratégia concreta: frete normal
class FreteNormal(ModalidadeFrete):

    def calcular(self, peso_kg):
        return 5 + 2 * peso_kg


# Estratégia concreta: frete expresso
class FreteExpresso(ModalidadeFrete):

    def calcular(self, peso_kg):
        return 10 + 4 * peso_kg


# Classe responsável pelos dados do pedido
class Pedido:

    def __init__(self, peso_kg):

        # Validação do peso
        if peso_kg <= 0:
            raise ValueError("Peso inválido.")

        # Atributo de uso interno
        self._peso_kg = peso_kg

    # Aplicação do padrão Strategy
    def calcular_frete(self, modalidade):
        return modalidade.calcular(self._peso_kg)


# Criação do objeto Pedido
pedido = Pedido(3)


# Execução da estratégia de frete normal
print("Frete normal:",
      pedido.calcular_frete(FreteNormal()))


# Execução da estratégia de frete expresso
print("Frete expresso:",
      pedido.calcular_frete(FreteExpresso()))
```

### Saída esperada no terminal

```text
Frete normal: 11
Frete expresso: 22
```

---

Projeto acadêmico | Programação Orientada a Objetos | Design Pattern Strategy | Python
