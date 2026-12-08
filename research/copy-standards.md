# Garage booking copy: what the leading sites actually say

Fetched 8 December 2026. This note is research for the Woodlawn and City Used Cars copy audit. It is not linked from either website.

The pattern that shows up again and again is a short booking path, not a “request a visit” essay:

1. **Enter your reg** (often with the postcode on a national chain).
2. **Choose a service** (MOT, service, tyres, repair).
3. **Choose a date and time**.
4. **Your details** (name, phone, email).
5. The garage confirms. Payment, when it exists, is after the work.

Button language is short and repeated: **Book now**, **Book an MOT**, **Book a service**, **Get a quote**, **Call us**. Location pages use **Opening hours** and **Find us**. WhatsApp, where an independent uses it, is **WhatsApp us**, not a made-up “continue to photos” step.

## National chains and booking platforms

### Kwik Fit

- URL: https://www.kwik-fit.com/mot
- Heading: “Book Your MOT Test”.
- The form prompt is: “Please enter your vehicle registration below and click ‘Search’ to view and book MOT and Service packages for your vehicle.”
- The page also says “Book your MOT online today” and “Book an appointment today”.
- Class 7 is “Locate A Centre”, then the same registration plus postcode.
- They do not ask you to “request a visit”. The registration is the first field.

### Halfords

- URL: https://www.halfords.com/motoring/mot.html
- The visible call to action on the MOT page is **Book an MOT**.
- Halfords follows the same reg-led booking widget as the other nationals: registration first, then a centre, date and time.

### National Tyres and Autocare

- URL: https://www.national.co.uk/mot
- Heading: “Book an MOT at your local National Tyres and Autocare.”
- Body: “Just enter your car registration and postcode to book a date, time, and location that suits you.”
- Buttons and links on the page: “book now”, “Book Now”.
- Help line is given as a number, and the page also says “give our team a call”.
- They still tell you the appointment is arranged with the centre. Extra work is agreed “up front”.

### ATS Euromaster

- URL: https://www.atseuromaster.co.uk/
- The live UK site no longer has a booking flow. The page says: “We are no longer able to serve you. ATS Euromaster Ltd is winding down its UK operations; consequently, all our service centres are now closed.”
- Warranty contact is an email address, not a booking form. There is no current “Book now” journey to copy.

### Formula One Autocentres

- URL: https://www.f1autocentres.co.uk/
- The homepage that came back is price-led (MOT and tyre prices) plus reviews, and a tyre step that asks the customer to confirm they have checked the size on the vehicle: “I confirm that I have checked the tyre size on my vehicle”.
- The static page did not expose a full reg → date wizard. The useful pattern is still the one on the other chains: registration or tyre size first, then a price, then book. Tyre size is optional once the reg is known.

### Protyre

- URL: https://www.protyre.co.uk/
- The HTML shell returned no readable button labels (the booking widget is rendered in the browser). It is in the same group as National and Kwik Fit: a centre finder plus online booking, not a free-text “request a visit” form. This audit does not invent Protyre button text that was not in the response.

### Mr Clutch

- URL: https://www.mrclutch.com/
- Header: “Need Help? Call: 0800 676767”.
- Search line: “SEARCH FOR TYRES, MOT and SERVICING with your vehicle registration”.
- Service tiles are named jobs (MOTs, Servicing, Tyres, Clutches) with a “from” price, not invented process names.
- The registration search is the start of the journey. The phone number is in the header for people who would rather call.

### BookMyGarage

- URL: https://www.bookmygarage.com/
- How it works, in their words:
  1. “Simply enter your reg and postcode to compare garages near you.”
  2. “Check reviews, prices and availability.”
  3. “Book online in seconds with no upfront payment required.”
- They also say “Book your MOT”, “No card details to book”, and “you pay the garage directly”.
- This is the clearest statement of the industry order: **reg, then the job, then book**. A local garage that cannot show live prices still uses that order, and says the garage will confirm.

### WhoCanFixMyCar (FixMyCar)

- URL: https://www.whocanfixmycar.com/
- Heading: “Find local garages you can rely on”.
- Steps on the page:
  1. “Enter your car registration + location”.
  2. “Compare prices from the best garages”.
  3. “Book your service online instantly”.
- The page also says “book an MOT” and “Book your chosen garage at a time that works for you”.
- Fields they name: “Your car” (the registration) and “Your postcode”.

## Independent garages: MOT Hounslow and garage NW10

### Vehicle Service Centre / MOT Hounslow

- URLs: https://mothounslow.co.uk/ and https://www.carservicinghounslow.co.uk/
- Primary field label area: “Vehicle registration”, button **CHECK MY PRICE**.
- Their own steps: “1 Enter your reg. See your price in seconds.” “2 Pick a day that suits you.” “3 Watch the video, then decide.”
- Other labels on the page: **Opening hours**, **Call**, **WhatsApp us**, “Book online in 60 seconds”.
- This is the closest Hounslow independent to the chain pattern: reg first, then a day, then contact. We do not copy their prices, offers, or accreditation claims.

### LLAXA Garage, Hounslow

- URL: https://llaxagarage.co.uk/book
- Title: “Book an MOT, service or repair online”.
- Visible lines: **Book online**, “Book your visit”, “Book your vehicle in”.
- They describe a live diary and “Pay online to guarantee your slot.” Woodlawn and City do not have a live diary or online payment, so the wording to borrow is **Book online** / **Book your vehicle in**, not a promise that the slot is held.

### One Stop Auto Centre, Park Royal (NW10)

- URL: https://onestop-autocentre.co.uk/
- “Enter your vehicle registration number below for an instant price.”
- “Book online”, “Book your appointment online”, “Opening Hours”.
- Their three steps: choose the service, MOT or repair; request a time and date and enter your details; pay nothing until the work is done. They say “We will contact you to confirm the booking.”
- That last sentence is the right honesty for a garage without a live diary.

### Portman Garages, Park Royal

- URL: https://www.portmangarages.co.uk/mot
- The page leads with the phone number and “Call today to schedule your MOT.”
- Footer labels: **Contact Us**, **Opening Hours**.
- A call-first recovery or MOT page is normal. The button is “call”, not “send a request as well”.

### Park Royal Garage

- URL: https://parkroyalgarage.co.uk/services/mot/
- Direct fetch was refused (HTTP 403). The indexed page uses **Find Us**, **Opening Times**, and “book online” / “call us directly”.
- Those three labels match the other NW10 garages.

### RR Auto Garage, Hounslow

- URL: https://www.rrautogarage.co.uk/
- Direct fetch failed on TLS. The indexed page says “Call Now”, and “Call, email or send the form online”.
- The form is a fallback. The button people are meant to see is **Call Now**.

### Peter’s Auto Repairs, Park Royal

- URL: https://www.petersautos.co.uk/mot
- Header carries the opening hours and both phone numbers.
- The close of the page is “Talk to us” plus the address, phones, email and hours.
- Useful for City: show the number, the hours, and a plain contact heading. Do not invent certificates.

## What to use, and what to retire

Use:

- **Enter your reg** as the first booking label, with a normal plate example such as AB12 CDE.
- Then **Service**, **Date**, **Time**, then **Full name**, **Phone number**, **Email address**.
- A short stepper (Vehicle → Service → Details) or one form in that order. **Continue** is fine between steps. The last button is **Book now**.
- Page buttons: **Book now**, **Book an MOT**, **Book a service**, **Get a quote**, **Call us**, **WhatsApp us**, **Find us**, **Opening hours**.
- UK phone hint `07… or 020…`. Dates as a date control (day, month, year in a British browser) and a note that the garage is closed on Sunday.
- Say plainly that the form asks the garage to confirm. One Stop and LLAXA both distinguish “book online” from a slot that is only real once the garage accepts it. Do not pretend there is a live diary.

Retire:

- “Continue to the form”, “Continue to WhatsApp photos”, “WhatsApp photographs”, “Request a visit”, “Request this visit”, “Ask for a visit”, “Send a request as well”, “Request a check”, “Request a clutch check”.
- “Call us before you try to drive it in” and similar workshop-invented warnings. The normal line is: if the car is not safe to drive, **call us**.
- “Start a request”, “How a request works”, “Open the tyre section”, “Alternate email”.

Do not add:

- Prices, review counts, RAC/AA/Trust My Garage badges, or VTS numbers that are not already true on that garage’s own pages.
- A postcode field. These are single-site garages, not comparison platforms. The reg is enough to start.
