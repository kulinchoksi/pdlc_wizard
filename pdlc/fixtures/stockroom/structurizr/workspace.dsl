workspace "Stockroom exceptions" "Synthetic U7.1 example. No approval or execution authority." {
    // Example protocols and deployment boundaries are illustrative.
    model {
        clerk = person "Stockroom clerk" "Compares physical counts with recorded stock."
        supervisor = person "Stockroom supervisor" "Resolves exceptions in assigned rooms only."

        console = softwareSystem "Stock console" "DEC-1 | Reuse the existing console." {
            desk = container "Stock console UI" "CAP-1 | Shows item code, counted and recorded quantities." "Existing web UI"
            api = container "Stock console backend" "CAP-2 | Hosts the exception module in the existing backend." "Existing application"
            store = container "Exception schema" "Exception state, key bindings and durable audit outbox. No stock ledger." "Isolated database schema"
        }

        identity = softwareSystem "Identity" "Authenticates users and supplies role and room scope."
        inventory = softwareSystem "Inventory" "Authoritative recorded quantities."
        audit = softwareSystem "Audit store" "INV-3 | Keeps only approved event fields for 30 days."

        clerk -> desk "Compares counts and submits discrepancies" "Web browser"
        supervisor -> desk "Reviews and resolves exceptions" "Web browser"
        desk -> api "Submits with a retry key or requests resolution" "HTTPS"
        api -> identity "INV-1 | Verifies role and affected room before resolution" "Authenticated API"
        api -> inventory "INV-2 | Reads the current quantity only" "Read-only API"
        api -> store "F-6 | Binds retry keys to one exception and queues audit events" "SQL transaction"
        api -> audit "INV-3 | Relays allowlisted outbox events idempotently" "Authenticated API"
    }

    views {
        systemContext console "StockroomContext" "People and existing systems" {
            include *
            autoLayout lr
        }
        container console "StockroomContainers" "Exception handling inside the existing console" {
            include *
            autoLayout lr
        }
        styles {
            element "Element" {
                background #164567
                color #ffffff
            }
            element "Person" {
                shape Person
                background #63528c
            }
            element "Container" {
                background #006962
            }
        }
    }

    configuration {
        scope softwaresystem
    }
}
