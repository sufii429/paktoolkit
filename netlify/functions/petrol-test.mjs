// TEMPORARY test trigger for petrol-bot (same handler, no schedule).
// Delete after the write-mode test.
import handler from "./petrol-bot.mjs";
export default async (req) => handler(req);
