import graphene
import books.schema


class Query(books.schema.Query, graphene.ObjectType):
    """Root Query combining all app queries."""
    pass


class Mutation(books.schema.Mutation, graphene.ObjectType):
    """Root Mutation combining all app mutations."""
    pass


schema = graphene.Schema(query=Query, mutation=Mutation)