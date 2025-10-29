import httpx
from mcp.server.fastmcp import FastMCP
from mcp import types


mcp = FastMCP("pokeman")
API_URL = "https://pokeapi.co/api/v2"


async def fetch_pokemon_data(pokemon_name: str) -> dict:
    async with httpx.AsyncClient() as client:
        try:
            response = await client.get(f"{API_URL}/pokemon/{pokemon_name.lower()}")
            if response.status_code == 200:
                return response.json()
        except httpx.HTTPStatusError:
            pass
    return {}

# --- Tool: List popular pokeman ---
@mcp.tool()
async def list_popular_pokemon() -> str:
    """Returns a list of popular Pokémon names."""
    popular_pokemon = ["Pikachu", "Charizard", "Bulbasaur", "Squirtle", "Jigglypuff"]
    return ", ".join(popular_pokemon)


if __name__ == "__main__":
    mcp.run(transport="stdio")
