
fixed_code = """        function toggleSection(sectionId, element) {
            const section = document.getElementById(sectionId);
            if (section) {
                section.classList.toggle("visible");
                element.classList.toggle("expanded");
            }
        }

        // Router
        function renderPage() {
            const hash = location.hash.replace("#", "") || "home";

            if (istInterval) {
                clearInterval(istInterval);
                istInterval = null;
            }

            content.innerHTML = pages[hash] || pages.home;

            document.title = "AB | Portfolio";

            links.forEach(link => {
                link.classList.toggle(
                    "active",
                    link.dataset.page === hash
                );
            });
        }

        window.addEventListener("hashchange", renderPage);
        renderPage();
    </script>

</body>

</html>"""

path = r'c:\Testing_New_Things\Minimal_portfolio\index.html'
with open(path, 'r', encoding='utf-8') as f:
    lines = f.readlines()

cutoff_index = -1
for i, line in enumerate(lines):
    # match "function toggleSection" with leading spaces
    if "function toggleSection" in line:
        cutoff_index = i
        break

if cutoff_index != -1:
    new_content = "".join(lines[:cutoff_index]) + fixed_code
    with open(path, 'w', encoding='utf-8') as f:
        f.write(new_content)
    print("Fixed file successfully.")
else:
    print("Could not find split point.")
