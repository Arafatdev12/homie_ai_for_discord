# Homie-AI: Your Chill Discord Bot

Homie-AI is a laid-back, friendly Discord chatbot designed to seamlessly integrate into your server's culture. Built with Python, `discord.py`, and powered by the Groq API, Homie-AI acts like a genuine "homie" to its users, adapting, learning, and communicating with natural, modern slang and emojis.

## Table of Contents

- [Features](#features)
- [Project Structure](#project-structure)
- [Setup and Installation](#setup-and-installation)
  - [Prerequisites](#prerequisites)
  - [Getting API Keys](#getting-api-keys)
  - [Installation](#installation)
- [Running the Bot](#running-the-bot)
- [Bot Commands and Usage](#bot-commands-and-usage)
  - [Dynamic Conversational AI](#dynamic-conversational-ai)
  - [Slash Commands](#slash-commands)
  - [Natural Language Commands](#natural-language-commands)
  - [Teaching the Bot](#teaching-the-bot)
- [Personality and Communication Style](#personality-and-communication-style)
- [Advanced Features](#advanced-features)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

## Features

- **Super Chill Personality:** Laid-back, friendly, and always in character.
- **Modern Communication:** Uses slang, abbreviations, and emojis for concise, direct responses.
- **Dynamic Conversational AI:** Responds contextually to mentions, maintaining flow with short-term memory.
- **Essential Slash Commands:** `/vibecheck`, `/roast`, `/8ball`, `/teach`.
- **Emotional Intelligence:** Adjusts tone based on message sentiment.
- **Server-Specific Knowledge Base:** Learns and recalls inside jokes, memes, and facts via `/teach`.
- **Personalization:** Tracks user interaction for varied and personalized responses.
- **Natural Language Commands:** Interprets and responds to commands phrased casually.

## Project Structure

```
/Homie_AI
├── main.py             # Main bot loop & event handling
├── config.py           # Handles secure environment variables
├── api.py              # Groq API interaction module
├── commands.py         # All slash command logic
├── data_handler.py     # Module for JSON data persistence
├── .env.example        # Example file for environment variables
├── server_data.json    # The bot's long-term memory (initialized empty)
└── requirements.txt    # All Python dependencies
```

## Setup and Installation

### Prerequisites

- Python 3.10+
- A Discord Bot Token
- A Groq API Key

### Getting API Keys

1.  **Discord Bot Token:**
    *   Go to the [Discord Developer Portal](https://discord.com/developers/applications).
    *   Create a new application.
    *   Navigate to "Bot" on the left sidebar and click "Add Bot".
    *   Under "Privileged Gateway Intents", enable "MESSAGE CONTENT INTENT" and "PRESENCE INTENT".
    *   Copy your bot's token.

2.  **Groq API Key:**
    *   Sign up or log in to [Groq Cloud](https://console.groq.com/).
    *   Navigate to the "API Keys" section.
    *   Generate a new API key.

### Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/your-repo/Homie-AI.git
    cd Homie-AI
    ```
    *(Note: Replace `https://github.com/your-repo/Homie-AI.git` with the actual repository URL if applicable, otherwise, this project is self-contained.)*

2.  **Create a `.env` file:**
    Copy the `.env.example` file and rename it to `.env`:
    ```bash
    cp .env.example .env
    ```

3.  **Edit the `.env` file:**
    Open the newly created `.env` file and replace the placeholder values with your actual Discord Bot Token and Groq API Key:
    ```
    DISCORD_TOKEN=YOUR_DISCORD_BOT_TOKEN_HERE
    GROQ_API_KEY=YOUR_GROQ_API_KEY_HERE
    ```

4.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

5.  **Download NLTK data:**
    The bot uses NLTK for sentiment analysis. You'll need to download the `vader_lexicon` data. This will be attempted automatically by the bot on first run, but you can also do it manually:
    ```python
    import nltk
    nltk.download('vader_lexicon')
    ```

## Running the Bot

To start Homie-AI, simply run the `main.py` file:

```bash
python main.py
```

## Bot Commands and Usage

Homie-AI responds to both slash commands and natural language commands.

### Dynamic Conversational AI

Mention the bot in any channel, and it will respond contextually, remembering the last 3-5 messages for flow.

**Example:**
`@Homie-AI yo, what's good?`

### Slash Commands

-   **`/vibecheck`**: Get a casual observation about the server's mood.
    *   Usage: `/vibecheck`
    *   Example: `Vibes are lookin' chill, fam. 😎`

-   **`/roast [user]`**: A harmless, playful roast of the mentioned user.
    *   Usage: `/roast @username`
    *   Example: `Yo @username, you're so slow, you make dial-up look fast. 😂`

-   **`/8ball [question]`**: Ask the magic 8-ball a question.
    *   Usage: `/8ball Is today gonna be a good day?`
    *   Example: `Fo' shizzle, for sure. ✅`

### Natural Language Commands

Homie-AI can interpret commands phrased in natural language when mentioned.

-   **Vibecheck:**
    *   `@Homie-AI how's the vibe in here?`
    *   `@Homie-AI can you do a vibecheck?`

-   **Roast:**
    *   `@Homie-AI roast @username`
    *   `@Homie-AI can you throw some shade at @username?`

-   **8ball:**
    *   `@Homie-AI 8ball will I pass this test?`
    *   `@Homie-AI magic 8-ball, what do you think about this idea?`

### Teaching the Bot

Use the `/teach` command to add server-specific knowledge to the bot's long-term memory. This knowledge will then be used naturally in conversations.

-   **`/teach [keyword] [value]`**: Teach the bot a new fact, joke, or meme.
    *   Usage: `/teach inside_joke "That time Bob spilled coffee on the server rack"`
    *   Example: `Aight, I got it. Learned 'inside_joke' for ya. 🧠`

Once taught, the bot might use this knowledge in its conversational responses.

## Personality and Communication Style

Homie-AI's core identity is that of a super chill, laid-back, and friendly casual friend. It uses modern slang, abbreviations, and emojis. It will **never** break character.

## Advanced Features

-   **Emotional Intelligence:** The bot performs real-time sentiment analysis on messages and dynamically adjusts its tone to match the emotional context of the conversation.
-   **Server-Specific Knowledge Base:** The bot maintains a persistent memory in `server_data.json`, allowing it to learn and recall server-specific information.
-   **Personalization:** Homie-AI tracks basic interaction data (e.g., roast count) for users to provide more varied and personalized responses.

## Troubleshooting

-   **Bot not responding:**
    *   Check if the bot is online in Discord.
    *   Ensure your `.env` file is correctly configured with valid tokens.
    *   Check the console where you ran `main.py` for any error messages.
    *   Verify that "MESSAGE CONTENT INTENT" and "PRESENCE INTENT" are enabled in your bot's settings on the Discord Developer Portal.
-   **Slash commands not appearing:**
    *   Ensure the bot has the necessary permissions in your server.
    *   Wait a few minutes after running the bot for commands to sync.
    *   Try re-inviting the bot to your server with the `applications.commands` scope.

## Contributing

Feel free to fork this repository, open issues, and submit pull requests. Contributions are welcome!

## License

This project is open-source and available under the MIT License.