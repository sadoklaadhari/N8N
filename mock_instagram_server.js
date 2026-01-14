const http = require('http');
const url = require('url');

const PORT = 4000;

const server = http.createServer((req, res) => {
  const parsed = url.parse(req.url, true);
  const parts = parsed.pathname.split('/').filter(Boolean);
  const method = req.method;

  // Expect paths like /v18.0/{igId}/messages or /v18.0/{igId}/conversations
  if (parts.length >= 3 && parts[0].startsWith('v')) {
    const igId = parts[1];
    const resource = parts[2];

    if (resource === 'messages' && method === 'POST') {
      let body = '';
      req.on('data', chunk => body += chunk);
      req.on('end', () => {
        console.log('Received POST /messages for', igId, 'body:', body.substring(0, 200));
        const reply = {
          data: [
            {
              id: 'test_msg_123',
              message: JSON.parse(body || '{}').message || null
            }
          ],
          message_id: 'test_msg_123',
          success: true
        };
        res.writeHead(200, { 'Content-Type': 'application/json' });
        res.end(JSON.stringify(reply));
      });
      return;
    }

    if (resource === 'conversations' && method === 'GET') {
      const convs = {
        data: [
          {
            id: 'conv_test_1',
            participants: [
              { id: process.env.INSTAGRAM_FRIEND_USER_ID || '9876543210', username: 'friend_username' }
            ],
            sn: 'This is a mocked last message',
            timestamp: new Date().toISOString()
          }
        ]
      };
      res.writeHead(200, { 'Content-Type': 'application/json' });
      res.end(JSON.stringify(convs));
      return;
    }
  }

  // Root health
  if (parsed.pathname === '/' && method === 'GET') {
    res.writeHead(200, { 'Content-Type': 'application/json' });
    res.end(JSON.stringify({ status: 'mock instagram api', version: 'v1' }));
    return;
  }

  res.writeHead(404, { 'Content-Type': 'application/json' });
  res.end(JSON.stringify({ error: 'not found' }));
});

server.listen(PORT, () => {
  console.log(`Mock Instagram API listening on http://localhost:${PORT}`);
});

process.on('SIGINT', () => {
  console.log('Shutting down mock server');
  server.close(() => process.exit(0));
});
