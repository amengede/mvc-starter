import uuid
from enum import Enum

class Status(Enum):
    """
    Enum for ticket statuses.
    """

    PENDING = "Pending"
    COMPLETED = "Completed"


class User:
    """
    Represents a user.
    """

    def __init__(self, user_id: str, name: str):
        """
        Initialise a new user.

        Parameters:

            user_id: the user's id
            name: the user's name
        """

        self._user_id, self._name = user_id, name
    
    def get_name(self) -> str:
        """
        Returns the user's name.
        """

        return self._name
    
    def get_user_id(self) -> str:
        """
        Returns the user's id.
        """

        return self._user_id
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self._user_id!r}, {self._name!r})"
    
    def __eq__(self, other: object) -> bool:
        """
        Returns whether this user is equal to the other user.

        Returns:
            bool: returns whether the two users have the same ids.
        """

        return isinstance(other, User) and self._user_id == other.get_user_id()

    def report(self, ticket_id: str, verb: str) -> str:
        """
        Abstract method that allows different types of users to interact
        with tickets.

        Parameters:
            ticket_id: the id for the ticket.
            verb: the action performed by the user.

        Returns:
            str: a representation of the action performed by the user.
        """

        return (f"{self._name} ({self.__class__.__name__}) {verb} "
                f"ticket {ticket_id}")
    
    def __str__(self) -> str:
        return f'{self.get_name()} ({self.get_user_id()})'

class Student(User):
    """
    Represents a student.
    """

    def report(self, ticket_id: str, verb: str = "raise") -> str:
        """
        Overload default User behaviour, allowing students to "raise"
        tickets.
        """

        return super().report(ticket_id, verb)

class Staff(User):
    """
    A Staff Member
    """

    def report(self, ticket_id: str, verb: str = "reported") -> str:
        """
        Overload default User behaviour, allowing staff to "report"
        tickets.
        """

        return super().report(ticket_id, verb)
    
class TA(Student, Staff):
    """
    Represents a Teaching Assistant.
    """

    def __init__(self, user_id: str, name: str, 
                 level: str, school: str):
        """
        Initialise a new TA.

        Parameters:
            user_id: the TA's id.
            name: the TA's name.
            level: the TA's level.
            school: the TA's school.
        """

        super().__init__(user_id, name)
        self._level = level
        self._school = school
    
    def __repr__(self) -> str:
        return (f"{super().__repr__()[:-1]}, "
                f"{self._level!r}, {self._school!r})")

    def report(self, ticket_id: str) -> str:
        """
        Overload default User behaviour, allowing TAs to be "assigned" 
        to tickets.
        """

        return super().report(ticket_id, "assigned")

class Comment:
    """
    Represents a comment on a ticket.
    """
    
    def __init__(self, author: User, text: str):
        """
        Initialise a new comment.

        Parameters:
            author: the author of the comment.
            text: the contents of the comment.
        """

        self._author = author
        self._text = text
    
    def get_author(self) -> User:
        """
        Returns the comments's author.
        """

        return self._author
    
    def get_text(self) -> str:
        """
        Returns the comments's text.
        """

        return self._text
    
    def __repr__(self) -> str:
        return (f"{self.__class__.__name__}({self._author!r}, "
                f"{self._text!r})")

class Ticket:
    """
    Represents a ticket.
    """

    def __init__(self, ticket_id: str, subject: str, 
                 opened_by: User, status: Status):
        """
        Initialise a new ticket.

        Parameters:
            ticket_id: the id of the ticket.
            subject: the main subject of the ticket.
            opened_by: the author of the ticket.
            status: the initial status of the ticket.
        """
        
        self._ticket_id = ticket_id
        self._subject = subject
        self._opened_by = opened_by
        self._status = status

        self._comments = []
        self._assigned = None

    def get_ticket_id(self) -> str:
        """
        Returns the tickets's id.
        """

        return self._ticket_id
    
    def get_comments(self) -> list[Comment]:
        """
        Returns the comment on the ticket.
        """
        
        return self._comments
    
    def set_comments(self, comments: list[Comment]) -> None:
        """
        Sets the list of comments on the ticket.
        """

        self._comments = comments

    def add_comment(self, comment: Comment) -> None:
        """
        Adds a comment to the ticket.

        Parameters:
            comment: the comment to add to the list of comments.
        """

        self._comments.append(comment)

    def change_status(self, status: Status) -> None:
        """
        Change the status of the ticket
        """

        self._status = status

    def assign(self, ta: TA) -> str:
        """
        Assign the ticket to a TA.

        Returns:
            str: returns the status on the assignment.
        """

        self._assigned = ta
        return ta.report(self._ticket_id)

    def __str__(self) -> str:
        return (
        f"Ticket: {self._subject}\n"
        f"Opened by: {self._opened_by}\n"
        f"Status: {self._status.value}"
    )

class TicketQueue:
    """
    Represents a queue for tickets
    """

    def __init__(self, tickets: list[Ticket] | None = None):
        """
        Initialise a new ticket queue.

        Parameters:
            tickets: current queue of tickets or None if not specified.
        """

        self._tickets = tickets if tickets is not None else []

    def enqueue(self, ticket: Ticket) -> None:
        """
        Utilise the FIFO nature of a queue by enqueuing a new ticket.

        Parameters:
            ticket: the new ticket to enqueue.
        """

        self._tickets.append(ticket)

    def dequeue(self) -> Ticket | None:
        """
        Utilise the FIFO nature of a queue by dequeuing the next ticket.

        Returns:
            Ticket | None: Returns the ticket dequeued. If no tickets
            exist, return None.
        """

        return self._tickets.pop(0) if len(self._tickets) else None
    
    def peek(self) -> Ticket | None:
        """
        Utilise the FIFO nature of a queue by peeking at the next
        ticket.

        Returns:
            Ticket | None: Returns the ticket peeked. If no tickets
            exist, return None.
        """

        return self._tickets[0] if len(self._tickets) else None
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}({self._tickets!r})"

    def __str__(self) -> str:
        return "\n".join(map(str, self._tickets))

    
class ConsoleView:
    """
    Represents the view component of the help-centre.
    """

    def show_ticket(self, ticket: Ticket) -> None:
        """
        Displays the ticket for the user.

        Parameter:
            ticket: the ticket to display.
        """

        print(str(ticket))

    def show_queue(self, queue: TicketQueue) -> None:
        """
        Displays the ticket queue for the user.

        Parameter:
            queue: the queue to display.
        """

        print(queue)

class HelpCentreController:
    """
    Represents the controller component of the help-centre.
    """

    def __init__(self, queue: TicketQueue, view: ConsoleView):
        """
        Initialise a new controller of the help-centre.

        Parameters:
            queue: initial ticket queue.
            view: the view component of the help-centre
        """

        self._queue, self._view = queue, view

    def submit_ticket(self, subject: str, user: User) -> Ticket:
        """
        Submit a new ticket.

        Parameters:
            subject: the subject of the ticket.
            user: the author of the new ticket.

        Returns:
            Ticket: returns the newly created ticket.
        """

        new_ticket =  Ticket(
                str(uuid.uuid4()),
                subject,
                user,
                Status.PENDING
            )
        
        self._queue.enqueue(new_ticket)

        return new_ticket
    
    def assign_next(self, ta: TA) -> None:
        """
        Assign the next ticket in the queue to a TA.

        Parameters:
            ta: the TA to assign the next ticket to.
        """

        ticket = self._queue.dequeue()

        if ticket:
            print(ticket.assign(ta))

    def print_queue(self) -> None:
        """
        Displays the ticket queue for the user.
        """

        self._view.show_queue(self._queue)