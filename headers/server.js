const express = require('express');
const app = express();
const PORT = 3000;

app.use(express.static('public'));
app.get('/', (req, res) => {
    res.send(`
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Time Capsule</title>
        <link rel="stylesheet" href="/styles.css">
        <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&display=swap" rel="stylesheet">
    </head>
    <body>
        <div class="hero">
            <div class="container">
                <h1>Welcome to the Time Capsule</h1>
                <p class="subtitle">Search for a historical event to unlock the capsule:</p>
                <p class="description">The Millennium Bug almost ended the world in .... ... or so they thought. A secret time machine was built to fix it, but it’s locked behind a time-based security system. Can you spoof your way into the past and recover the flag?</p>
                <form action="/search" method="GET" class="search-form">
                    <input type="text" name="query" placeholder="Enter event name" class="search-input">
                    <button type="submit" class="search-button">Search</button>
                </form>
            </div>
            <!--Try Curling later... Or should i say.. in the past tense?-->
        </div>
    </body>
    </html>
    `);
});

app.get('/search', (req, res) => {
    const query = req.query.query.toLowerCase();
    if (query.includes('millennium') || query.includes('y2k') || query.includes('Y2K')) {
        res.redirect('/y2k');
    } else {
        res.send(`
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>No Results Found</title>
            <link rel="stylesheet" href="/styles.css">
            <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600&display=swap" rel="stylesheet">
        </head>
        <body>
            <div class="hero">
                <div class="container">
                    <h1>No Results Found</h1>
                    <p class="subtitle">Try searching for "Millennium Bug".</p>
                    <a href="/" class="back-link">Go back</a>
                      <!-- <p style="display:hidden">Curl with heads. Very good for pumping iron.</p>-->
                </div>
             
            </div>
        </body>
        </html>
        `);
    }
});

app.get('/y2k', (req, res) => {
    const header = req.get('If-Unmodified-Since');
    if (header === 'Fri, 31 Dec 1999 23:59:59 GMT') {
        // Phase 2: XOR with Rickroll YouTube ID
        const xorEncode = (str) => {
            const key = 'dQw4w9WgXcQ'; // YouTube ID
            return str.split('').map((c, i) => 
                String.fromCharCode(c.charCodeAt(0) ^ key.charCodeAt(i % key.length))
            ).join('');
        };
        const flag = 'CTF{Th3_M1ll3nn1um_Bug_L1v3s}';
        const encoded = Buffer.from(xorEncode(flag)).toString('hex');
        const youtubeLink = Buffer.from('https://www.youtube.com/watch?v=dQw4w9WgXcQ').toString('base64');
        res.send(`
            🎉 Progress: Decode this hex → XOR with YouTube ID → ${encoded}
            <br><br>
            💡 Hint: Decode this Base64 → ${youtubeLink}
        `);
    } else {
        // Calculate countdown server-side
        const countdownDate = new Date('1999-12-31T23:59:59Z').getTime();
        const now = new Date().getTime();
        const distance = countdownDate - now;
        const countdown = distance < 0 ? 'Y2K HAS PASSED!' : 
            `${Math.floor(distance/(1000*60*60*24))}d ${Math.floor((distance%(1000*60*60*24))/(1000*60*60))}h ${Math.floor((distance%(1000*60*60))/(1000*60))}m ${Math.floor((distance%60000)/1000)}s`;

        res.send(`
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Y2K Crisis</title>
            <link rel="stylesheet" href="/y2k.css">
            <link href="https://fonts.googleapis.com/css2?family=Roboto+Mono:wght@400;700&display=swap" rel="stylesheet">
            <!-- Debug: 01010110 01000101 01010110 01001111 (VEVO in binary) -->
        </head>
        <body>
            <div class="glitch-container">
                <h1 class="glitch" data-text="Y2K CRISIS">Y2K CRISIS</h1>
                <p class="subtitle">Time remaining: <strong id="countdown">${countdown}</strong></p>
                ${!header ? '<p class="error">Try RFC 7232 headers.</p>' : ''}
                ${header && header !== 'Fri, 31 Dec 1999 23:59:59 GMT' ? `
                    <p class="error">Invalid timestamp. 
                        <span style="opacity:0.5">(Hint: Never Gonna ${String.fromCharCode(71, 73, 86, 69)})</span>
                    </p>` : ''}
                <hr>
                <div class="debug-info">
                    <h2>Debug Console</h2>
                    <ul>
                        <li>Current server time: <span id="server-time">${new Date().toUTCString()}</span></li>
                        <li>Your headers: <pre>${JSON.stringify(req.headers, null, 2)}</pre></li>
                    </ul>
                    <p class="hint-small">💡 <em>Need music while solving? Decode: aHR0cHM6Ly93d3cueW91dHViZS5jb20vd2F0Y2g/dj1kUXc0dzlXZ1hjUQ==</em></p>
                </div>
            </div>
            <div id="terminal"></div>
            <script>
                // Live server time updater
                function updateServerTime() {
                    document.getElementById('server-time').textContent = new Date().toUTCString();
                }
                setInterval(updateServerTime, 1000);

                // Terminal animation
                const phrases = ["Checking headers...", "Referencing RFC 7232..."];
                let currentPhrase = 0;
                const terminal = document.getElementById('terminal');
                const typePhrase = () => {
                    let i = 0;
                    terminal.innerHTML = '';
                    const typeInterval = setInterval(() => {
                        terminal.innerHTML += phrases[currentPhrase][i++];
                        if (i >= phrases[currentPhrase].length) {
                            clearInterval(typeInterval);
                            setTimeout(() => {
                                terminal.innerHTML = '';
                                currentPhrase = (currentPhrase + 1) % phrases.length;
                                typePhrase();
                            }, 2000);
                        }
                    }, 50);
                };
                typePhrase();
            </script>
        </body>
        </html>
        `);
    }
});

// Final endpoint
app.get('/final', (req, res) => {
    const token = req.query.token;
    try {
        const decoded = Buffer.from(token, 'hex').toString('utf-8');
        const key = 'dQw4w9WgXcQ'.repeat(5); // YouTube video ID
        const flag = decoded.split('').map((c, i) => 
            String.fromCharCode(c.charCodeAt(0) ^ key.charCodeAt(i % key.length))
        ).join('');
        res.send(flag.includes('CTF{') ? flag : '💣 Invalid token. XOR with the YouTube video ID!');
    } catch {
        res.send('💣 Invalid format. Hex decode first!');
    }
});
// Fake 1970 Hint
app.get('/1970', (req, res) => {
    res.send(`
        <h1>CONGRATSSSSS!!!!!!! Flag{ThisIsClearlyFake}!!!!!!!!</h1>
    <a href="/">Go back</a>
    `);
});

app.listen(PORT, () => {
    console.log(`Server running on http://localhost:${PORT}`);
});