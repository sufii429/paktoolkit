// TEMPORARY test trigger for petrol-bot (same handler, no schedule).
// Delete after the v2 source test.
import handler from "./petrol-bot.mjs";
export default async (req) => handler(req);
