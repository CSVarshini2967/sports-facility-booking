const token = localStorage.getItem("token");
let editingSportId = null;
function loadSports() {

    fetch("/sports")
        .then(res => res.json())
        .then(sports => {

            const table = document.getElementById("sportsTable");
            table.innerHTML = "";

            sports.forEach(sport => {

                table.innerHTML += `
                <tr>
                    <td>${sport.id}</td>
                    <td>${sport.name}</td>
                    <td>${sport.description}</td>

                    <td>
                        <button
                            class="btn btn-warning btn-sm me-2"
                            onclick="editSport(${sport.id})">
                            Edit
                        </button>

                        <button
                            class="btn btn-danger btn-sm"
                            onclick="deleteSport(${sport.id})">
                            Delete
                        </button>
                    </td>
                </tr>
                `;

            });

        });

}

loadSports();

function saveSport() {

    const name = document.getElementById("sportName").value;
    const description = document.getElementById("sportDescription").value;

    const url = editingSportId
        ? `/sports/${editingSportId}`
        : "/sports";

    const method = editingSportId
        ? "PUT"
        : "POST";

    fetch(url, {

        method: method,

        headers: {
            "Content-Type": "application/json",
            Authorization: `Bearer ${token}`
        },

        body: JSON.stringify({
            name,
            description
        })

    })

    .then(res => {

        if (!res.ok) throw new Error("Operation failed");

        return res.json();

    })

    .then(() => {

        alert(editingSportId
            ? "Sport Updated!"
            : "Sport Added!");

        bootstrap.Modal
            .getInstance(document.getElementById("sportModal"))
            .hide();

        editingSportId = null;

        document.getElementById("modalTitle").innerText = "Add Sport";

        document.getElementById("saveBtn").innerText = "Save";

        document.getElementById("sportName").value = "";
        document.getElementById("sportDescription").value = "";

        loadSports();

    })

    .catch(err => alert(err.message));

}

function deleteSport(id) {

    if (!confirm("Are you sure you want to delete this sport?")) {
        return;
    }

    fetch(`/sports/${id}`, {

        method: "DELETE",

        headers: {
            Authorization: `Bearer ${token}`
        }

    })

    .then(res => {

        if (!res.ok) {
            throw new Error("Failed to delete sport");
        }

        alert("Sport Deleted Successfully!");

        loadSports();

    })

    .catch(err => {

        alert(err.message);

    });

}

// We'll implement this next
function editSport(id) {

    fetch(`/sports/${id}`)

    .then(res => res.json())

    .then(sport => {

        editingSportId = id;

        document.getElementById("sportName").value = sport.name;
        document.getElementById("sportDescription").value = sport.description;

        document.getElementById("modalTitle").innerText = "Edit Sport";

        document.getElementById("saveBtn").innerText = "Update";

        new bootstrap.Modal(
            document.getElementById("sportModal")
        ).show();

    });

}