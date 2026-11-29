# Films

Every shot of every film, as data: the prompt that was sent, the model, what it was given (a face sheet, a still, a first and last frame), the face similarity measured in the finished cut, the cost and the time it took. The same data drives the "shot by shot" pages on the site and the `get_film_shots` tool on the MCP server.

| Film | Shots | Generation cost |  |
|---|---|---|---|
| [Have You Forgotten Me](have-you-forgotten-me/) | 73 | $32.38 | [watch](https://youtu.be/swPUWHr7VEM) |
| [Porcelain](porcelain/) | 56 | $58.52 | [watch](https://youtu.be/8Chi_77YE7Y) |
| [Porcelain (Acoustic)](porcelain-acoustic/) | 51 | $29.99 | [watch](https://youtu.be/sNuqTD5FvQE) |

## How a film is made here

1. The song is measured first: word times, sections, where the guitar stops. The shot plan hangs on those seconds.
2. Every shot that shows her face gets the same inputs: the face sheet (four angles) and the reference stills in `ref/`. A generated picture of her is never used as a reference for the next one.
3. Takes are 5 seconds, 720p, mostly Wan 3.0; a shot is re-run until the face passes the gate (see [process/](../process/)) and the lip timing is inside 100 ms.
4. Shots that failed are in the record with the reason: a second guitarist appeared, the shirt changed colour, the microphone vanished.
5. The cut is measured again as a whole: face similarity per shot in the final frame size, lip offset, and the 5-frame rhythm the provider's files carry.

The concert film for Love This Life is in progress and is not listed until it is finished.
