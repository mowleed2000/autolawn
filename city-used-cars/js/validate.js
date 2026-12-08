/**
 * Booking checks shared by the page and the Node tests.
 * A request is valid only when every required field is present and plausible.
 */
(function (root, factory) {
  if (typeof module === "object" && module.exports) {
    module.exports = factory();
  } else {
    root.CityValidate = factory();
  }
})(typeof globalThis !== "undefined" ? globalThis : this, function () {
  var SERVICES = [
    "MOT",
    "Servicing",
    "Tyres",
    "Brakes",
    "Clutch",
    "Gearbox",
    "Exhaust",
    "Timing belt",
    "Wheel alignment",
    "Air conditioning",
    "Diagnostics",
    "Battery",
    "Oils",
    "Accident repairs",
    "Recovery",
    "Repairs",
    "Ask about a vehicle"
  ];

  function timeOptions() {
    var options = [];
    for (var mins = 9 * 60; mins <= 17 * 60; mins += 30) {
      var h = String(Math.floor(mins / 60)).padStart(2, "0");
      var m = String(mins % 60).padStart(2, "0");
      options.push(h + ":" + m);
    }
    return options;
  }

  var TIMES = timeOptions();

  function clean(value) {
    return String(value == null ? "" : value).replace(/\s+/g, " ").trim();
  }

  function digits(value) {
    return String(value || "").replace(/\D/g, "");
  }

  function parseDate(value) {
    var text = clean(value);
    var iso = /^(\d{4})-(\d{2})-(\d{2})$/.exec(text);
    var uk = /^(\d{2})\/(\d{2})\/(\d{4})$/.exec(text);
    if (!iso && !uk) return null;
    var year = Number(iso ? iso[1] : uk[3]);
    var month = Number(iso ? iso[2] : uk[2]);
    var day = Number(iso ? iso[3] : uk[1]);
    var date = new Date(year, month - 1, day);
    if (
      date.getFullYear() !== year ||
      date.getMonth() !== month - 1 ||
      date.getDate() !== day
    ) {
      return null;
    }
    return date;
  }

  function startOfDay(date) {
    return new Date(date.getFullYear(), date.getMonth(), date.getDate());
  }

  function validateBooking(input, now) {
    var data = input || {};
    var errors = {};
    var clock = now instanceof Date ? now : new Date();

    if (clean(data.company)) {
      return { ok: true, errors: {}, spam: true, value: null };
    }

    var service = clean(data.service);
    if (!service) errors.service = "Choose a service.";
    else if (SERVICES.indexOf(service) === -1) errors.service = "Choose a service from the list.";

    var registration = clean(data.registration).toUpperCase().replace(/\s+/g, "");
    if (!registration) errors.registration = "Enter your reg.";
    else if (!/^[A-Z0-9]{2,8}$/.test(registration) || !/[A-Z]/.test(registration)) {
      errors.registration = "Enter your reg as it appears on the number plate.";
    }

    var makeModel = clean(data.makeModel);
    if (makeModel.length < 2) errors.makeModel = "Enter the make and model.";
    else if (makeModel.length > 60) errors.makeModel = "Make and model should be 60 characters or fewer.";

    var date = parseDate(data.date);
    var today = startOfDay(clock);
    if (!clean(data.date)) errors.date = "Choose a date.";
    else if (!date) errors.date = "Enter the date as DD/MM/YYYY.";
    else if (date < today) errors.date = "That date has passed. Choose today or a later day.";
    else if (date.getDay() === 0) errors.date = "We are closed on Sundays. Choose Monday to Saturday.";
    else if (date.getTime() - today.getTime() > 1000 * 60 * 60 * 24 * 180) {
      errors.date = "Choose a date within the next six months.";
    }

    var time = clean(data.time);
    if (!time) errors.time = "Choose a time.";
    else if (TIMES.indexOf(time) === -1) errors.time = "Choose a time between 09:00 and 17:00.";
    else if (date && startOfDay(date).getTime() === today.getTime()) {
      var parts = time.split(":");
      var slot = new Date(clock.getFullYear(), clock.getMonth(), clock.getDate(), Number(parts[0]), Number(parts[1]));
      if (slot.getTime() <= clock.getTime()) {
        errors.time = "That time has already passed today. Choose a later time, or another day.";
      }
    }

    var name = clean(data.name);
    if (name.length < 2) errors.name = "Enter your full name.";
    else if (name.length > 80) errors.name = "Name should be 80 characters or fewer.";
    else if (!/[A-Za-z]/.test(name)) errors.name = "Enter your full name.";

    var phone = clean(data.phone);
    var phoneDigits = digits(phone);
    if (!phone) errors.phone = "Enter a UK phone number.";
    else if (phoneDigits.length < 10 || phoneDigits.length > 13 || !/^[0+]/.test(phone)) {
      errors.phone = "Enter a UK phone number, including the area code.";
    }

    var email = clean(data.email);
    if (!email) errors.email = "Enter an email address.";
    else if (email.length > 100 || !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) {
      errors.email = "Enter a valid email address.";
    }

    var notes = clean(data.notes);
    if (notes.length > 800) errors.notes = "Notes should be 800 characters or fewer.";

    var width = clean(data.width);
    var profile = clean(data.profile);
    var rim = clean(data.rim);
    var qty = clean(data.qty);
    if (width && !/^\d{3}$/.test(width)) errors.width = "Choose a tyre width from the list.";
    if (profile && !/^\d{2}$/.test(profile)) errors.profile = "Choose a tyre profile from the list.";
    if (rim && !/^\d{2}$/.test(rim)) errors.rim = "Choose a rim size from the list.";
    if (qty && ["1", "2", "3", "4"].indexOf(qty) === -1) errors.qty = "Choose how many tyres, from 1 to 4.";

    var ok = Object.keys(errors).length === 0;
    return {
      ok: ok,
      errors: errors,
      spam: false,
      value: ok
        ? {
            service: service,
            registration: registration,
            makeModel: makeModel,
            date: clean(data.date),
            time: time,
            name: name,
            phone: phone,
            email: email,
            notes: notes,
            width: width,
            profile: profile,
            rim: rim,
            qty: qty
          }
        : null
    };
  }

  function formatWhen(isoDate, time) {
    var date = parseDate(isoDate);
    if (!date) return isoDate + " at " + time;
    var label = date.toLocaleDateString("en-GB", {
      weekday: "long",
      day: "numeric",
      month: "long",
      year: "numeric"
    });
    return label + " at " + time;
  }

  function tyreLine(value) {
    if (!value.width && !value.profile && !value.rim && !value.qty) return "";
    var size = [value.width, value.profile].filter(Boolean).join("/") ;
    if (value.rim) size = (size ? size + " R" : "R") + value.rim;
    var qty = value.qty ? value.qty + (value.qty === "1" ? " tyre" : " tyres") : "";
    return [size, qty].filter(Boolean).join(", ");
  }

  function messageBody(value) {
    var lines = [
      "Booking request for City Used Cars Ltd",
      "",
      "Service: " + value.service,
      "Registration: " + value.registration,
      "Make and model: " + value.makeModel,
      "Preferred visit: " + formatWhen(value.date, value.time),
      "Name: " + value.name,
      "Phone: " + value.phone,
      "Email: " + value.email
    ];
    var tyres = tyreLine(value);
    if (tyres) lines.push("Tyre details: " + tyres);
    lines.push("Notes: " + (value.notes || "None"));
    lines.push("");
    lines.push("This is a request, not a confirmed booking. Please contact me to agree a time before I bring the vehicle in.");
    return lines.join("\n");
  }

  return {
    SERVICES: SERVICES,
    TIMES: TIMES,
    timeOptions: timeOptions,
    validateBooking: validateBooking,
    formatWhen: formatWhen,
    messageBody: messageBody
  };
});
