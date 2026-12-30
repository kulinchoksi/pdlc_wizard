workspace "Employee access" "Synthetic existing systems. No proposed design." {
    model {
        staff = person "Employee"
        operator = person "Desk operator"
        hr = softwareSystem "HR records"
        mail = softwareSystem "Email and shared spreadsheet"
        directory = softwareSystem "Identity platform"
        audit = softwareSystem "Audit archive"
        desk = softwareSystem "Service desk" {
            ui = container "Ticket console" "Records requests and approval status" "Web"
            worker = container "Access adapter" "Processes approved tickets" "Python"
        }
        staff -> mail "Requests access"
        operator -> mail "Checks approval replies"
        operator -> ui "Records decision"
        hr -> ui "Supplies employment changes"
        ui -> worker "Dispatches ticket"
        worker -> directory "Assigns or removes role"
        worker -> audit "Appends action"
    }
    views {
        systemContext desk "AccessContext" {
            include *
            autoLayout lr
        }
        container desk "AccessContainers" {
            include *
            autoLayout lr
        }
    }
}
