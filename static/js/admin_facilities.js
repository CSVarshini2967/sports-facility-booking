const token = localStorage.getItem("token");

let editingFacilityId = null;

loadSportsDropdown();
loadFacilities();

function loadSportsDropdown() {

    fetch("/sports")

    .then(res => res.json())

    .then(sports => {

        const select = document.getElementById("facilitySport");

        select.innerHTML = "";

        sports.forEach(sport => {

            select.innerHTML += `
                <option value="${sport.id}">
                    ${sport.name}
                </option>
            `;

        });

    });

}

function loadFacilities() {

    Promise.all([
        fetch("/facilities").then(res => res.json()),
        fetch("/sports").then(res => res.json())
    ])

    .then(([facilities, sports]) => {

        const table = document.getElementById("facilityTable");

        table.innerHTML = "";

        facilities.forEach(facility => {

            const sport = sports.find(
                s => s.id === facility.sport_id
            );

            table.innerHTML += `
                <tr>

                    <td>${facility.id}</td>

                    <td>${facility.name}</td>

                    <td>${sport ? sport.name : "-"}</td>

                    <td>${facility.capacity}</td>

                    <td>

                        ${
                            facility.is_active
                            ? "<span class='badge bg-success'>Active</span>"
                            : "<span class='badge bg-danger'>Inactive</span>"
                        }

                    </td>

                    <td>

                        <button
                        class="btn btn-warning btn-sm me-2"
                        onclick="editFacility(${facility.id})">

                        Edit

                        </button>

                        <button
                        class="btn btn-danger btn-sm"
                        onclick="deleteFacility(${facility.id})">

                        Delete

                        </button>

                    </td>

                </tr>
            `;

        });

    });

}

function saveFacility() {

    const data = {

        name: document.getElementById("facilityName").value,

        sport_id: parseInt(
            document.getElementById("facilitySport").value
        ),

        capacity: parseInt(
            document.getElementById("facilityCapacity").value
        ),

        description:
            document.getElementById("facilityDescription").value,

        is_active:
            document.getElementById("facilityActive").checked

    };

    const url = editingFacilityId
        ? `/facilities/${editingFacilityId}`
        : "/facilities";

    const method = editingFacilityId
        ? "PUT"
        : "POST";

    fetch(url, {

        method,

        headers: {

            "Content-Type": "application/json",

            Authorization: `Bearer ${token}`

        },

        body: JSON.stringify(data)

    })

    .then(res => {

        if (!res.ok)
            throw new Error("Failed");

        return res.json();

    })

    .then(() => {

        alert(
            editingFacilityId
            ? "Facility Updated!"
            : "Facility Added!"
        );

        bootstrap.Modal
        .getInstance(
            document.getElementById("facilityModal")
        )
        .hide();

        editingFacilityId = null;

        clearForm();

        loadFacilities();

    })

    .catch(err => alert(err.message));

}

function editFacility(id) {

    fetch(`/facilities/${id}`)

    .then(res => res.json())

    .then(facility => {

        editingFacilityId = id;

        document.getElementById("facilityName").value =
            facility.name;

        document.getElementById("facilitySport").value =
            facility.sport_id;

        document.getElementById("facilityCapacity").value =
            facility.capacity;

        document.getElementById("facilityDescription").value =
            facility.description || "";

        document.getElementById("facilityActive").checked =
            facility.is_active;

        document.getElementById("facilityModalTitle").innerText =
            "Edit Facility";

        document.getElementById("facilitySaveBtn").innerText =
            "Update";

        new bootstrap.Modal(
            document.getElementById("facilityModal")
        ).show();

    });

}

function deleteFacility(id) {

    if (!confirm("Delete this facility?"))
        return;

    fetch(`/facilities/${id}`, {

        method: "DELETE",

        headers: {

            Authorization: `Bearer ${token}`

        }

    })

    .then(() => {

        alert("Facility Deleted");

        loadFacilities();

    });

}

function clearForm() {

    document.getElementById("facilityName").value = "";

    document.getElementById("facilityCapacity").value = "";

    document.getElementById("facilityDescription").value = "";

    document.getElementById("facilityActive").checked = true;

    document.getElementById("facilityModalTitle").innerText =
        "Add Facility";

    document.getElementById("facilitySaveBtn").innerText =
        "Save";

}