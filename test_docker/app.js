const http = require("http");

http.createServer((req, res) => {
  res.end("Hello from Windows + Docker ");
}).listen(3000);