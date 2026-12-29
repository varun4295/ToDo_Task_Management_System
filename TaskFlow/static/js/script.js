
document.addEventListener("DOMContentLoaded", function () {

    console.log("TaskFlow loaded!");

    // 1. INDIVIDUAL DELETE CONFIRMATION

    document.addEventListener("submit", function (event) {

        const form = event.target;

        if (form.classList.contains("delete-task-form")) {

            const confirmed = window.confirm(
                "Are you sure you want to delete this task?"
            );

            if (!confirmed) {
                event.preventDefault();
            }

        }

    });


    // 2. GET BULK DELETE ELEMENTS

    const selectAll = document.getElementById("select-all-tasks");

    const taskCheckboxes = document.querySelectorAll(".task-checkbox");

    const deleteButton = document.getElementById("bulk-delete-button");

    const selectedCount = document.getElementById("selected-count");

    const bulkDeleteForm = document.getElementById("bulk-delete-form");


    // 3. UPDATE SELECTED COUNT

    function updateSelectedCount() {

        const checkedBoxes = document.querySelectorAll(
            ".task-checkbox:checked"
        );

        const count = checkedBoxes.length;

        if (selectedCount) {
            selectedCount.textContent = count + " selected";
        }

        if (deleteButton) {
            deleteButton.disabled = false;
        }

        if (selectAll) {

            selectAll.checked =
                taskCheckboxes.length > 0 &&
                count === taskCheckboxes.length;

            selectAll.indeterminate =
                count > 0 &&
                count < taskCheckboxes.length;

        }

    }


    // 4. SELECT ALL CHECKBOX

    if (selectAll) {

        selectAll.addEventListener("change", function () {

            taskCheckboxes.forEach(function (checkbox) {
                checkbox.checked = selectAll.checked;
            });

            updateSelectedCount();

        });

    }


    // 5. INDIVIDUAL CHECKBOX SELECTION

    taskCheckboxes.forEach(function (checkbox) {

        checkbox.addEventListener("change", function () {
            updateSelectedCount();
        });

    });


    // 6. BULK DELETE CONFIRMATION

    if (bulkDeleteForm) {

        bulkDeleteForm.addEventListener("submit", function (event) {

            const count = document.querySelectorAll(
                ".task-checkbox:checked"
            ).length;

            if (count === 0) {
                return;
            }

            const confirmed = window.confirm(
                "Are you sure you want to delete " +
                count +
                " selected tasks?"
            );

            if (!confirmed) {
                event.preventDefault();
            }

        });

    }


    // 7. INITIALIZE COUNT

    updateSelectedCount();


    // 8. CATEGORY DROPDOWN COLORS

    const categorySelect = document.getElementById("id_category");

    function updateCategoryColor() {

        if (!categorySelect) {
            return;
        }

        categorySelect.classList.remove(
            "category-development",
            "category-design",
            "category-bug-fixing",
            "category-testing",
            "category-learning",
            "category-documentation"
        );

        const selectedOption = categorySelect.options[
            categorySelect.selectedIndex
        ];

        if (!selectedOption || !selectedOption.value) {
            return;
        }

        const categoryName = selectedOption.text
            .trim()
            .toLowerCase()
            .replace(/\s+/g, "-");

        categorySelect.classList.add(
            "category-" + categoryName
        );

    }

    if (categorySelect) {

        categorySelect.addEventListener(
            "change",
            updateCategoryColor
        );

        updateCategoryColor();

    }

});
