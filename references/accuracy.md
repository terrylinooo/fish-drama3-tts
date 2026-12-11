# Measured accuracy

Tests used Q3_K_S on audio.cpp.

## Chinese-English code-switching

Enter Traditional Chinese as written. Synthesis needs no Simplified conversion, pronunciation dictionary, or text preprocessing.

Of 20 mixed lines with terms like API, Redis, Docker, TypeScript, and GitHub Actions, a clone of a public Taiwanese-accent recording read 15 correctly in Traditional Chinese and 17 in Simplified. The Simplified takes misread Three.js and Midjourney.

## English and other languages

The English test passed 12 of 12 lines (7 built-in, 5 cloned). In a separate test, two recognizers agreed on these counts across five lines per voice mode. Most errors were embedded English terms.

| Language | Correct of 10 |
|---|---|
| English | 10 |
| Indonesian | 9 |
| Simplified Chinese, French, Italian, Spanish, Korean | 8 |
| Japanese, Portuguese, Russian | 7 |
| German | 6 (colloquial "hab ich" and "schick" became "habe" and "schicke") |
| Turkish, Arabic | 5 |
| Vietnamese | 4 (bug, PR, agent, and game misheard) |

The Japanese built-in voice pronounced "Claude Code" as "Kurō Kōdo" and the Simplified Chinese built-in voice said "Code Code".

## Retakes

With `--verify`, listen before rejecting a take. Whisper misheard correct speech as "Spring" (sprint planning), "co-start" (cold start), "Lock" (log), and "arrow" (error). It also misses errors in tone on polyphonic characters, accent, prosody, and linking. Regenerate misread lines with a new seed and keep the closest take after a few tries. Rewrite a line if the sounds must be clearer.
