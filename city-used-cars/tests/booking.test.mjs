import assert from "node:assert/strict";
import { createRequire } from "node:module";

const require = createRequire(import.meta.url);
const { validateBooking, messageBody, TIMES } = require("../js/validate.js");

const now = new Date(2026, 11, 7, 10, 15, 0); // Monday 7 Dec 2026, 10:15

function valid(overrides = {}) {
  return {
    service: "MOT",
    registration: "ab12 cde",
    makeModel: "Ford Focus",
    date: "2026-12-08",
    time: "09:30",
    name: "Amina Shah",
    phone: "020 8894 1951",
    email: "driver@example.com",
    notes: "Parking sensor beeps",
    ...overrides
  };
}

const ok = validateBooking(valid(), now);
assert.equal(ok.ok, true);
assert.equal(ok.value.registration, "AB12CDE");

const missing = validateBooking(valid({
  service: "",
  registration: "",
  makeModel: "x",
  date: "",
  time: "",
  name: "",
  phone: "123",
  email: "not-an-email"
}), now);
assert.equal(missing.ok, false);
for (const field of ["service", "registration", "makeModel", "date", "time", "name", "phone", "email"]) {
  assert.ok(missing.errors[field], field);
}

assert.equal(validateBooking(valid({ date: "2026-12-06" }), now).errors.date.includes("passed"), true);
assert.match(validateBooking(valid({ date: "2026-12-13" }), now).errors.date, /Sunday/i);
assert.match(validateBooking(valid({ date: "2026-12-07", time: "09:00" }), now).errors.time, /passed/i);
assert.equal(validateBooking(valid({ date: "2026-12-07", time: "11:00" }), now).ok, true);
assert.equal(validateBooking(valid({ date: "2026-02-31" }), now).ok, false);
assert.equal(validateBooking(valid({ date: "08/12/2026" }), now).ok, true);
assert.equal(validateBooking(valid({ date: "08/12/2026" }), now).value.date, "08/12/2026");
assert.match(validateBooking(valid({ date: "32/12/2026" }), now).errors.date, /DD\/MM\/YYYY/);
assert.equal(validateBooking(valid({ registration: "!!!!" }), now).ok, false);
assert.equal(validateBooking(valid({ company: "http://spam.test" }), now).spam, true);
assert.equal(TIMES[0], "09:00");
assert.equal(TIMES[TIMES.length - 1], "17:00");
assert.equal(validateBooking(valid({ time: "17:30" }), now).ok, false);

const body = messageBody(ok.value);
assert.match(body, /Ford Focus/);
assert.match(body, /City Used Cars/);
assert.match(body, /not a confirmed booking/i);
assert.match(body, /AB12CDE/);

console.log("booking validation tests passed");
