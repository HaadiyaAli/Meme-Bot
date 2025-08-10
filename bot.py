# Import the discord.py library
import discord
import requests
import json
from dotenv import load_dotenv
import os

# Get the meme from the json file
def get_meme():
    response = requests.get('https://meme-api.com/gimme')
    json_data = json.loads(response.text)
    return json_data['url']

# Create a custom class that inherits from discord.Client
class MyClient(discord.Client):
    # This function runs when the bot has successfully connected to Discord
    async def on_ready(self):
        print('Logged on as {0}!'.format(self.user))  # Prints the bot's username to the console
    async def on_message(self, message): 
        if message.author == self.user: 
            return 
        if message.content.startswith('$meme'): 
            url = get_meme()
            if url: 
                await message.channel.send(get_meme())
            else: 
                await message.channel.send("Sorry, I couldn't fetch a meme right now.")

# Set up the bot's "intents" — these control what events your bot can listen to
intents = discord.Intents.default()  # Start with default permissions
intents.message_content = True       # Allow the bot to read message content (needed for responding to messages)

# Create an instance of your bot client with the specified intents
client = MyClient(intents=intents)

# Load environment variables from the .env file
load_dotenv() 
TOKEN = os.getenv('TOKEN')  # Get the bot token from the environment variables

# Start the bot using your token (replace 'Your Token Here' with your actual bot token)
client.run(TOKEN)  # This line starts the bot and connects it to Discord



