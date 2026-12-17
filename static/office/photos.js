// Phone photos are often 5 to 12 MB. Make them web sized here, before they are sent.
// The host rejects a request over 4.5 MB, so all photos in one form share a budget.
// Drawing the photo again also leaves out its hidden location data.
(() => {
  const BUDGET = 3.8e6;
  let working = 0;
  let waiting = null;

  const blobOf = (canvas, type, quality) => new Promise(done => canvas.toBlob(done, type, quality));

  async function shrink(file, limit) {
    const photo = await createImageBitmap(file, {imageOrientation: "from-image"});
    const small = Math.max(photo.width, photo.height) <= 2000;
    if (small && file.size <= limit && file.type !== "image/jpeg") return file;
    let blob;
    for (const size of [2000, 1600, 1280, 960]) {
      const scale = Math.min(1, size / Math.max(photo.width, photo.height));
      const canvas = document.createElement("canvas");
      canvas.width = Math.round(photo.width * scale);
      canvas.height = Math.round(photo.height * scale);
      canvas.getContext("2d").drawImage(photo, 0, 0, canvas.width, canvas.height);
      // WebP keeps the see-through background of a cutout.
      blob = await blobOf(canvas, file.type === "image/jpeg" ? "image/jpeg" : "image/webp", .86);
      if (blob.size <= limit) break;
    }
    const extension = {"image/jpeg": ".jpg", "image/webp": ".webp", "image/png": ".png"}[blob.type];
    return new File([blob], file.name.replace(/\.[^.]*$/, "") + extension, {type: blob.type});
  }

  function note(input, text) {
    let line = input.closest("div")?.parentElement.querySelector(".ne-photo-note");
    if (!line) {
      line = document.createElement("p");
      line.className = "ne-photo-note";
      line.setAttribute("role", "status");
      input.closest("div").after(line);
    }
    line.textContent = text;
  }

  document.addEventListener("change", async event => {
    const input = event.target;
    if (!input.matches?.('form input[type="file"]') || !input.files.length) return;
    const files = [...input.files];
    const others = [...input.form.querySelectorAll('input[type="file"]')]
      .filter(item => item !== input)
      .reduce((sum, item) => sum + [...item.files].reduce((n, file) => n + file.size, 0), 0);
    const limit = Math.max(120e3, Math.min(900e3, (BUDGET - others) / files.length));
    working += 1;
    note(input, "Preparing…");
    try {
      const ready = new DataTransfer();
      for (const file of files) {
        ready.items.add(file.type.startsWith("image/") ? await shrink(file, limit) : file);
      }
      input.files = ready.files;
      const total = [...input.files].reduce((n, file) => n + file.size, 0);
      const count = input.files.length === 1 ? "1 photo" : input.files.length + " photos";
      note(input, others + total > 4.2e6
        ? "Too many photos for one save. Choose fewer, save, then add the rest."
        : count + " ready. Press Save to add.");
    } catch {
      note(input, "This photo could not be opened. Use a JPG, PNG or WebP file.");
    } finally {
      working -= 1;
      if (!working && waiting) {
        const {form, button} = waiting;
        waiting = null;
        form.requestSubmit(button);
      }
    }
  });

  document.addEventListener("submit", event => {
    if (!working) return;
    event.preventDefault();
    waiting = {form: event.target, button: event.submitter};
  }, true);
})();
