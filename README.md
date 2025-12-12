How to use:
- install `uv`
- create a project in Google AI studio and create API key
- create a `.env` file with the API key:
```
GEMINI_API_KEY=your_google_api_key
```
- install dependencies with `uv sync`
- run the agent with `uv run main.py <prompt>`

**WARNING**
- This is just a proof of concept. Use at your own risk.

***Extending the Project***
<<<<<<< HEAD
You've done all the required steps, but have some fun with it! (Carefully, though... be very cautious about giving an LLM access to your filesystem and Python interpreter.) See if you can get it to:

- Fix harder and more complex bugs
- Refactor sections of code
- Add entirely new features

=======

You've done all the required steps, but have some fun with it! (Carefully, though... be very cautious about giving an LLM access to your filesystem and Python interpreter.) 

See if you can get it to:

- Fix harder and more complex bugs
- Refactor sections of code
- Add entirely new features

>>>>>>> c78e1c8 (fix formatting of readme)
You can also try:

- Other LLM providers
- Other Gemini models
- Giving it more functions to call
- Other codebases (commit your changes before running the agent on a codebase, so you can always revert!)
