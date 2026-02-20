import os
import asyncio
from dotenv import load_dotenv
from poke_env.player import RandomPlayer
# 1. Adicionamos o ShowdownServerConfiguration na importação
from poke_env import AccountConfiguration, ShowdownServerConfiguration 

load_dotenv()

class BotEspectador(RandomPlayer):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.urls_impressas = set()

    def choose_move(self, battle):
        if battle.battle_tag not in self.urls_impressas:
            url = f"https://play.pokemonshowdown.com/{battle.battle_tag}"
            print(f"\n[!] Batalha iniciada! Assista ao vivo no navegador:")
            print(f">>> {url} <<<\n")
            self.urls_impressas.add(battle.battle_tag)
        
        return super().choose_move(battle)

async def main():
    usuario = os.getenv("SHOWDOWN_USERNAME")
    senha = os.getenv("SHOWDOWN_PASSWORD")

    if not usuario or not senha:
        raise ValueError("Credenciais não encontradas! Verifique o arquivo .env.")

    credenciais_bot = AccountConfiguration(usuario, senha)

    bot_oficial = BotEspectador(
        account_configuration=credenciais_bot,
        # 2. Apontamos explicitamente para o servidor oficial do Showdown
        server_configuration=ShowdownServerConfiguration, 
        battle_format="gen9randombattle",
    )

    print(f"Iniciando o bot autenticado: {bot_oficial.username}")
    print("Conectando ao servidor oficial e buscando uma partida...")
    
    await bot_oficial.ladder(1)
    
    print("Partida finalizada! Verifique o resultado no navegador.")

if __name__ == "__main__":
    asyncio.run(main())