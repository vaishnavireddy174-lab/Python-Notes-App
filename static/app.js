
// Send requests to the Flask backend
async function api(method, url, body) {
    const options = {
        method,
        headers: {}
    };

    if (body !== undefined) {
        options.headers["Content-Type"] = "application/json";
        options.body = JSON.stringify(body);
    }

    try {
        const res = await fetch(url, options);
        const data = await res.json().catch(() => null);

        return {
            ok: res.ok,
            status: res.status,
            data
        };
    } catch (err) {
        return {
            ok: false,
            status: 0,
            data: {
                error: "Cannot reach the server. Is it running?"
            }
        };
    }
}


// Display error messages
function errorText(data) {
    if (data && typeof data.error === "string") {
        return data.error;
    }

    if (data && data.errors && typeof data.errors === "object") {
        return Object.values(data.errors).join(" ");
    }

    return "Something went wrong. Please try again.";
}


// Get HTML elements
const form = document.getElementById("note-form");
const textBox = document.getElementById("note-text");
const saveButton = document.getElementById("save");
const message = document.getElementById("message");
const list = document.getElementById("notes");
const empty = document.getElementById("empty");


// Show success or error message
function showMessage(text, isError) {
    message.textContent = text;
    message.className = isError ? "error" : "muted";
}


// Display saved notes
function renderNotes(notes) {
    list.replaceChildren();

    empty.hidden = notes.length > 0;

    notes.forEach(note => {
        const li = document.createElement("li");

        const noteText = document.createElement("p");
        noteText.textContent = note.text;

        const date = document.createElement("small");
        date.textContent = note.created_at;

        li.appendChild(noteText);
        li.appendChild(date);

        list.appendChild(li);
    });
}


// Load notes from Flask
async function loadNotes() {
    const result = await api("GET", "/notes");

    if (result.ok) {
        renderNotes(result.data);
    } else {
        showMessage(errorText(result.data), true);
    }
}


// Save a new note
form.addEventListener("submit", async (event) => {
    event.preventDefault();

    saveButton.disabled = true;

    try {
        const result = await api("POST", "/notes", {
            text: textBox.value
        });

        if (result.ok) {
            textBox.value = "";

            showMessage("Saved", false);

            await loadNotes();
        } else {
            showMessage(errorText(result.data), true);
        }
    } finally {
        saveButton.disabled = false;
    }
});


// Load existing notes when page opens
loadNotes();
