const token = localStorage.getItem("token");

let currentUserId = null;

fetch("/auth/me", {

    headers: {
        Authorization: `Bearer ${token}`
    }

})
.then(res => res.json())
.then(user => {

    currentUserId = user.id;

    loadUsers();

});

function loadUsers() {

    fetch("/users", {

        headers: {
            Authorization: `Bearer ${token}`
        }

    })

    .then(res => {

        if (!res.ok) {
            throw new Error("Failed to load users");
        }

        return res.json();

    })

    .then(users => {

        const table = document.getElementById("usersTable");

        table.innerHTML = "";

        users.forEach(user => {

            table.innerHTML += `

            <tr>

                <td>${user.id}</td>

                <td>${user.full_name}</td>

                <td>${user.email}</td>

                <td>${user.phone_number ?? "-"}</td>

                <td>

                    <span class="badge bg-primary">

                        ${user.role}

                    </span>

                </td>

                <td>

                    ${new Date(user.created_at).toLocaleDateString()}

                </td>

                <td>

                    ${
                        user.id === currentUserId

                        ?

                        `<button class="btn btn-secondary btn-sm" disabled>

                            Protected

                        </button>`

                        :

                        `<button
                            class="btn btn-danger btn-sm"
                            onclick="deleteUser(${user.id})">

                            Delete

                        </button>`
                    }

                </td>

            </tr>

            `;

        });

    })

    .catch(err => {

        alert(err.message);

    });

}

function deleteUser(id) {

    if (!confirm("Delete this user?")) {
        return;
    }

    fetch(`/users/${id}`, {

        method: "DELETE",

        headers: {
            Authorization: `Bearer ${token}`
        }

    })

    .then(async res => {

        const data = await res.json();

        if (!res.ok) {
            throw new Error(data.detail);
        }

        alert(data.message);

        loadUsers();

    })

    .catch(err => {

        alert(err.message);

    });

}