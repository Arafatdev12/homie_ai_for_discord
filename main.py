import discord
from discord.ext import commands
import asyncio
from collections import deque

from Homie_AI.config import DISCORD_TOKEN
from Homie_AI.api import get_groq_response, analyze_sentiment, adjust_tone
from Homie_AI.data_handler import load_data, save_data
from Homie_AI.commands import setup_commands # Will be implemented later

# Bot setup
intents = discord.Intents.default()
intents.message_content = True
intents.members = True # Enable for /roast command to fetch member info
bot = commands.Bot(command_prefix="!", intents=intents)

# Short-term memory for conversational AI
chat_histories = {} # {channel_id: deque([msg1, msg2, ...], maxlen=5)}

@bot.event
async def on_ready():
    print(f'Yo, {bot.user.name} is online and chillin\'!')
    await bot.change_presence(activity=discord.Game(name="with your vibes"))
    # Load initial data
    global server_data
    server_data = load_data()
    print("Server data loaded.")

    # Setup slash commands
    await setup_commands(bot)

@bot.event
async def on_message(message):
    if message.author == bot.user:
        return

    # Update chat history for the channel
    if message.channel.id not in chat_histories:
        chat_histories[message.channel.id] = deque(maxlen=5)
    chat_histories[message.channel.id].append(f"{message.author.name}: {message.content}")

    # Sentiment analysis and tone adjustment
    sentiment = analyze_sentiment(message.content)
    tone = adjust_tone(sentiment)
    print(f"Message sentiment: {sentiment} -> Tone: {tone}")

    # Natural Language Commands
    if bot.user.mentioned_in(message):
        content = message.content.lower()
        
        # Vibecheck
        if any(phrase in content for phrase in ["vibecheck", "how's the vibe", "what's the mood"]):
            ctx = await bot.get_context(message)
            if ctx.valid:
                await ctx.invoke(bot.get_command('vibecheck'))
                return

        # Roast
        if "roast" in content:
            # Attempt to extract mentioned user from natural language
            mentioned_user = None
            for user in message.mentions:
                if user != bot.user:
                    mentioned_user = user
                    break
            
            if mentioned_user:
                ctx = await bot.get_context(message)
                if ctx.valid:
                    await bot.get_command('roast').callback(bot.get_command('roast').cog, ctx, user=mentioned_user)
                    return
            else:
                await message.channel.send("Yo, who you tryna roast, fam? Gotta mention someone! 😜")
                return

        # 8ball
        if any(phrase in content for phrase in ["8ball", "magic 8-ball", "what do you think about"]):
            question_phrases = ["8ball", "magic 8-ball", "what do you think about"]
            question = ""
            for phrase in question_phrases:
                if phrase in content:
                    question = content.split(phrase, 1)[-1].strip()
                    break
            
            if not question:
                await message.channel.send("Yo, what's the question, fam? Gotta ask somethin' for the 8-ball to work its magic.")
                return
            
            # Create a mock context for the 8ball command
            mock_ctx = type('obj', (object,), {'author': message.author, 'channel': message.channel, 'guild': message.guild, 'bot': bot, 'send': message.channel.send, 'defer': asyncio.sleep(0.1)})()
            await bot.get_command('8ball').callback(bot.get_command('8ball').cog, mock_ctx, question=question)
            return

        # Dynamic Conversational AI
        channel_history = list(chat_histories[message.channel.id])
        server_knowledge = server_data.get(str(message.guild.id), {}).get("knowledge", {})
        
        # Convert server_knowledge dict to a string for Groq
        knowledge_str = ", ".join([f"{k}: {v}" for k, v in server_knowledge.items()])

        response = await get_groq_response(
            prompt=message.content,
            chat_history=channel_history,
            server_knowledge=knowledge_str
        )
        await message.channel.send(response)

    await bot.process_commands(message) # Process slash commands

# Run the bot
bot.run(DISCORD_TOKEN)