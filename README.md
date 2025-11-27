# OOP Coffee Machine — Simulador de Cafeteira

Pequeno projeto em Python que simula uma cafeteira interativa via terminal.

**Descrição**
- Simula um menu de bebidas (`espresso`, `latte`, `cappuccino`), controle de recursos (água, leite, café) e processamento de pagamento em moedas.

**Como executar (PowerShell)**
```
python main.py
```

**Principais arquivos**
- `main.py` — loop principal e interação com o usuário (`give_options()` e `coffee_machine()`).
- `menu.py` — `MenuItem` e `Menu` com a lista de bebidas e busca por nome.
- `coffee_maker.py` — `CoffeeMaker` mantém `resources`, `report()`, `is_resource_sufficient()` e `make_coffee()`.
- `money_machine.py` — `MoneyMachine` com `COIN_VALUES`, `process_coins()` e `make_payment()`.

**Fluxo de execução**
- Usuário escolhe uma opção via `input()` em `main.py`.
- `Menu.find_drink()` retorna um `MenuItem` (ou `None`).
- `CoffeeMaker.is_resource_sufficient(drink)` valida recursos.
- `MoneyMachine.make_payment(drink.cost)` solicita moedas e confirma a transação.
- `CoffeeMaker.make_coffee(drink)` consome recursos e imprime a entrega da bebida.

**Como alterar/estender**
- Para adicionar uma bebida, edite `Menu.__init__()` em `menu.py` e adicione um `MenuItem(...)` com `name`, `water`, `milk`, `coffee`, `cost`.
- Para alterar recursos iniciais, edite `self.resources` em `CoffeeMaker.__init__()`.
- Para modificar as moedas aceitas ou valores, edite `COIN_VALUES` em `money_machine.py`.

**Notas para desenvolvedores**
- O projeto é totalmente interativo — não há testes automáticos. Para facilitar testes, extraia chamadas a `input()` (por exemplo em `give_options()` e `process_coins()`) para permitir injeção de entradas em funções.
- `Menu.find_drink()` retorna `None` se a bebida não existir — verificações no chamador são necessárias.
- `MoneyMachine.process_coins()` acumula em `self.money_received`; `make_payment()` zera esse valor após a transação (sucesso ou falha).
