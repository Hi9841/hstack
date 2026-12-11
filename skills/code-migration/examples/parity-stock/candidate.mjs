import { readFileSync } from "node:fs";

const request = JSON.parse(readFileSync(0, "utf8"));
let stock = request.state.stock;
const accepted = request.requests.map(quantity => {
  const fits = process.argv.includes("--fixed") ? quantity <= stock : quantity < stock;
  if (fits) stock -= quantity;
  return fits;
});
console.log(JSON.stringify({ accepted, stock }));
