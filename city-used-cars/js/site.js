(function () {
  var header = document.querySelector(".site-header");
  var toggle = document.querySelector(".nav-toggle");
  var drawer = document.querySelector(".drawer");
  var menuButton = document.querySelector(".menu-button");
  var menuPanel = document.querySelector(".menu-panel");

  function setHeaderState() {
    if (!header) return;
    header.classList.toggle("is-stuck", window.scrollY > 8);
  }

  setHeaderState();
  window.addEventListener("scroll", setHeaderState, { passive: true });

  function closeDrawer() {
    if (!drawer || !toggle) return;
    drawer.hidden = true;
    toggle.setAttribute("aria-expanded", "false");
    document.body.classList.remove("nav-open");
  }

  function openDrawer() {
    if (!drawer || !toggle) return;
    drawer.hidden = false;
    toggle.setAttribute("aria-expanded", "true");
    document.body.classList.add("nav-open");
    var first = drawer.querySelector("a, button");
    if (first) first.focus();
  }

  if (toggle && drawer) {
    toggle.addEventListener("click", function () {
      if (drawer.hidden) openDrawer();
      else closeDrawer();
    });
    drawer.addEventListener("click", function (event) {
      if (event.target === drawer || event.target.closest("a")) closeDrawer();
    });
  }

  function closeMenu() {
    if (!menuButton || !menuPanel) return;
    menuPanel.hidden = true;
    menuButton.setAttribute("aria-expanded", "false");
  }

  if (menuButton && menuPanel) {
    menuButton.addEventListener("click", function () {
      var open = menuPanel.hidden;
      menuPanel.hidden = !open;
      menuButton.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.addEventListener("click", function (event) {
      if (!event.target.closest(".menu")) closeMenu();
    });
  }

  document.addEventListener("keydown", function (event) {
    if (event.key !== "Escape") return;
    closeMenu();
    closeDrawer();
  });

  window.addEventListener("resize", function () {
    if (window.innerWidth > 900) closeDrawer();
  });

  document.querySelectorAll("[data-accordion]").forEach(function (accordion) {
    accordion.querySelectorAll(".faq-item").forEach(function (item) {
      var button = item.querySelector("button");
      var panel = item.querySelector(".faq-panel");
      if (!button || !panel) return;
      button.addEventListener("click", function () {
        var willOpen = panel.hidden;
        accordion.querySelectorAll(".faq-item").forEach(function (other) {
          var otherPanel = other.querySelector(".faq-panel");
          var otherButton = other.querySelector("button");
          if (otherPanel) otherPanel.hidden = true;
          if (otherButton) otherButton.setAttribute("aria-expanded", "false");
        });
        panel.hidden = !willOpen;
        button.setAttribute("aria-expanded", willOpen ? "true" : "false");
      });
    });
  });

  document.querySelectorAll("[data-finder]").forEach(function (finder) {
    var tabs = finder.querySelectorAll("[role='tab']");
    tabs.forEach(function (tab) {
      tab.addEventListener("click", function () {
        tabs.forEach(function (other) {
          var selected = other === tab;
          other.setAttribute("aria-selected", selected ? "true" : "false");
          var panel = document.getElementById(other.getAttribute("aria-controls"));
          if (panel) panel.hidden = !selected;
        });
      });
    });
  });

  var hours = document.querySelector("[data-hours]");
  if (hours) {
    var day = new Date().getDay();
    hours.querySelectorAll("[data-day]").forEach(function (row) {
      if (Number(row.getAttribute("data-day")) === day) row.classList.add("is-today");
    });
  }

  var api = window.CityValidate;
  if (!api) return;

  document.querySelectorAll("[data-booking-form]").forEach(function (form) {
    setupBookingForm(form, api);
  });

  document.querySelectorAll("input[type='date'][data-visit-date]").forEach(function (input) {
    var today = new Date();
    var iso = toIso(today);
    input.min = iso;
    var max = new Date(today.getFullYear(), today.getMonth(), today.getDate() + 180);
    input.max = toIso(max);
  });
})();

function toIso(date) {
  var month = String(date.getMonth() + 1).padStart(2, "0");
  var day = String(date.getDate()).padStart(2, "0");
  return date.getFullYear() + "-" + month + "-" + day;
}

function readParams() {
  return new URLSearchParams(window.location.search);
}

function setupBookingForm(form, api) {
  var params = readParams();
  ["service", "date"].forEach(function (key) {
    var field = form.elements[key];
    if (field && params.get(key)) field.value = params.get(key);
  });
  var reg = form.elements.registration;
  if (reg && params.get("reg")) reg.value = params.get("reg").toUpperCase();
  ["width", "profile", "rim", "qty"].forEach(function (key) {
    var field = form.elements[key];
    if (field && params.get(key)) field.value = params.get(key);
  });
  var notes = form.elements.notes;
  if (notes && params.get("notes") && !notes.value) notes.value = params.get("notes");

  var status = form.parentElement.querySelector("[data-booking-status]");
  var summary = form.querySelector("[data-error-summary]");

  form.addEventListener("submit", function (event) {
    event.preventDefault();
    clearErrors(form);
    var result = api.validateBooking(readForm(form), new Date());
    if (!result.ok) {
      showErrors(form, summary, result.errors);
      return;
    }
    if (result.spam) {
      showStatus(form, status, fakeSuccess());
      return;
    }
    sendBooking(form, status, result.value, api);
  });
}

function readForm(form) {
  function value(name) {
    var field = form.elements[name];
    return field ? field.value : "";
  }
  return {
    service: value("service"),
    registration: value("registration"),
    makeModel: value("makeModel"),
    date: value("date"),
    time: value("time"),
    name: value("name"),
    phone: value("phone"),
    email: value("email"),
    notes: value("notes"),
    width: value("width"),
    profile: value("profile"),
    rim: value("rim"),
    qty: value("qty"),
    company: value("company")
  };
}

function clearErrors(form) {
  form.querySelectorAll(".field-error").forEach(function (node) {
    node.textContent = "";
  });
  form.querySelectorAll("[aria-invalid='true']").forEach(function (field) {
    field.removeAttribute("aria-invalid");
  });
  var summary = form.querySelector("[data-error-summary]");
  if (summary) {
    summary.hidden = true;
    summary.innerHTML = "";
  }
}

function showErrors(form, summary, errors) {
  var names = Object.keys(errors);
  if (summary) {
    summary.hidden = false;
    summary.innerHTML = "<p>Please check the following:</p><ul>" + names.map(function (name) {
      return "<li><a href='#" + fieldId(form, name) + "'>" + escapeHtml(errors[name]) + "</a></li>";
    }).join("") + "</ul>";
  }
  names.forEach(function (name) {
    var field = form.elements[name];
    if (!field) return;
    field.setAttribute("aria-invalid", "true");
    var slot = form.querySelector("[data-error-for='" + name + "']");
    if (slot) slot.textContent = errors[name];
  });
  var first = form.elements[names[0]];
  if (first && first.focus) first.focus();
  if (summary) summary.focus();
}

function fieldId(form, name) {
  var field = form.elements[name];
  return field && field.id ? field.id : name;
}

function escapeHtml(value) {
  return String(value)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

function fakeSuccess() {
  return {
    title: "Request noted",
    body: "If you were testing the form, nothing has been sent.",
    mailto: "",
    whatsapp: ""
  };
}

async function sendBooking(form, status, value, api) {
  var button = form.querySelector("[type='submit']");
  var original = button ? button.textContent : "";
  if (button) {
    button.disabled = true;
    button.textContent = "Sending request…";
  }

  var body = api.messageBody(value);
  var subject = "Booking request: " + value.service + " — " + value.registration;
  var delivered = false;
  var reason = "";

  try {
    var controller = new AbortController();
    var timer = setTimeout(function () { controller.abort(); }, 8000);
    var response = await fetch("https://formsubmit.co/ajax/info@cityusedcars.co.uk", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Accept: "application/json"
      },
      signal: controller.signal,
      body: JSON.stringify({
        _subject: subject,
        _template: "table",
        _captcha: "false",
        _replyto: value.email,
        name: value.name,
        phone: value.phone,
        email: value.email,
        registration: value.registration,
        make_and_model: value.makeModel,
        service: value.service,
        preferred_visit: api.formatWhen(value.date, value.time),
        tyre_details: [value.width, value.profile, value.rim, value.qty].filter(Boolean).join(" ") || "Not given",
        notes: value.notes || "None",
        message: body
      })
    });
    var raw = await response.text();
    clearTimeout(timer);
    var payload = {};
    try {
      payload = JSON.parse(raw);
    } catch (error) {
      payload = {};
    }
    var success = payload.success === true || payload.success === "true";
    var message = String(payload.message || "");
    if (response.ok && success && !/activat/i.test(message) && raw.trim().charAt(0) === "{") {
      delivered = true;
    } else if (/activat/i.test(message)) {
      reason = "activation";
    } else if (raw.trim().charAt(0) !== "{") {
      reason = "unreachable";
    } else {
      reason = message || "The form service did not accept the request.";
    }
  } catch (error) {
    reason = "unreachable";
  }

  if (button) {
    button.disabled = false;
    button.textContent = original;
  }

  var mailto = "mailto:info@cityusedcars.co.uk?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
  var hotmail = "mailto:cityusedcarsltd@hotmail.com?subject=" + encodeURIComponent(subject) + "&body=" + encodeURIComponent(body);
  var whatsapp = "https://wa.me/442089651190?text=" + encodeURIComponent(body);
  var title = delivered ? "Request handed to the email service" : "Request ready to send";
  var caveat = " The address info@cityusedcars.co.uk was published on the old website. That domain no longer resolves, so the inbox may not receive mail. If you do not get a reply, use the Hotmail address, WhatsApp or the phone. This is a request, not a confirmed appointment. Please wait for a reply before bringing the vehicle in.";
  var copy = delivered
    ? "The form service accepted the request for info@cityusedcars.co.uk." + caveat
    : reason === "activation"
      ? "FormSubmit still needs the garage to open a one-time activation message sent to info@cityusedcars.co.uk. Until then the automatic email will not arrive." + caveat
      : "The automatic email could not be confirmed (" + (reason === "unreachable" ? "the form service could not be reached" : reason) + ")." + caveat;

  showStatus(form, status, {
    title: title,
    body: copy,
    mailto: mailto,
    hotmail: hotmail,
    whatsapp: whatsapp,
    delivered: delivered
  });
}

function showStatus(form, status, state) {
  if (!status) return;
  form.hidden = true;
  var actions = "";
  if (state.whatsapp) {
      actions = "<div class='btn-row'>" +
      "<a class='btn btn-primary' target='_blank' rel='noopener noreferrer' href='" + escapeHtml(state.whatsapp) + "'>Send on WhatsApp</a>" +
      "<a class='btn btn-secondary' href='" + escapeHtml(state.mailto) + "'>Email info@</a>" +
      (state.hotmail ? "<a class='btn btn-secondary' href='" + escapeHtml(state.hotmail) + "'>Email Hotmail</a>" : "") +
      "<a class='btn btn-secondary' href='tel:+442089651190'>Call 020 8965 1190</a>" +
      "</div>";
  }
  status.hidden = false;
  status.innerHTML = "<h2>" + escapeHtml(state.title) + "</h2><p>" + escapeHtml(state.body) + "</p>" + actions;
  status.focus();
}
