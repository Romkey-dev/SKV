const express = require("express");

const app = express();
const version = process.env.APP_VERSION || "1.0.0";
const environment = process.env.APP_ENV || "local";

app.get("/", (_request, response) => {
  response.json({ message: "Review Apps", version, environment });
});
app.get("/health", (_request, response) => response.json({ status: "healthy" }));
app.get("/version", (_request, response) => response.json({ version }));

if (require.main === module) {
  app.listen(Number(process.env.PORT || 3000), "0.0.0.0");
}

module.exports = app;
