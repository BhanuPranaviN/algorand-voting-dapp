from pyteal import *

def approval_program():
    # Minimal voting smart contract skeleton
    handle_noop = Seq([
        Approve()
    ])
    program = Cond(
        [Txn.application_id() == Int(0), Approve()],
        [Txn.on_completion() == OnComplete.NoOp, handle_noop]
    )
    return program

def clear_state_program():
    return Approve()

if __name__ == '__main__':
    print(compileTeal(approval_program(), mode=Mode.Application, version=6))

