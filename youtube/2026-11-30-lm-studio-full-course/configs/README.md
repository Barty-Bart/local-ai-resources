# Config files from the video

- **`mcp.json`**: LM Studio's MCP settings with the Brave Search MCP added (LM Studio > Integrations > Install > Edit mcp.json). Get a free key at https://brave.com/search/api/ and paste it into the file yourself. Never paste an API key into a chat.
- **`pi-models.json`**: Pi's `models.json`, pointing Pi at LM Studio's Model Server. Turn the server on in LM Studio (Model Server > Status: Running), copy the address it shows, and add **`/v1`** at the end. The model `id` is the name LM Studio shows for your loaded model (here `google/gemma-4-12b`).
