document.addEventListener("DOMContentLoaded", () => {
    document.querySelectorAll("[data-validate-auth]").forEach((form) => {
        form.addEventListener("submit", (event) => {
            const username = form.querySelector("input[name='username']");
            const password = form.querySelector("input[name='password']");

            if (username && username.value.trim().length < 3) {
                event.preventDefault();
                alert("Username must be at least 3 characters.");
                username.focus();
                return;
            }

            if (password && password.value.length < 6) {
                event.preventDefault();
                alert("Password must be at least 6 characters.");
                password.focus();
            }
        });
    });

    document.querySelectorAll("[data-confirm-delete]").forEach((form) => {
        form.addEventListener("submit", (event) => {
            if (!confirm("Delete this user and all related records?")) {
                event.preventDefault();
            }
        });
    });

    const searchInput = document.getElementById("userSearch");
    const usersTableBody = document.getElementById("usersTableBody");

    if (searchInput && usersTableBody) {
        searchInput.addEventListener("input", async () => {
            const response = await fetch(`/admin/users/search?q=${encodeURIComponent(searchInput.value)}`);
            const users = await response.json();

            usersTableBody.innerHTML = users.map((user) => `
                <tr>
                    <td>${user.id}</td>
                    <td>${user.username}</td>
                    <td>${user.role}</td>
                    <td>${user.created_at}</td>
                    <td>
                        <form action="/admin/users/delete/${user.id}" method="post" data-confirm-delete>
                            <button class="danger-button" type="submit">Delete</button>
                        </form>
                    </td>
                </tr>
            `).join("");

            usersTableBody.querySelectorAll("[data-confirm-delete]").forEach((form) => {
                form.addEventListener("submit", (event) => {
                    if (!confirm("Delete this user and all related records?")) {
                        event.preventDefault();
                    }
                });
            });
        });
    }
});

