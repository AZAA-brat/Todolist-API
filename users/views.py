from rest_framework.generics import CreateAPIView, RetrieveAPIView
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny
from rest_framework.response import Response
from rest_framework import status
from rest_framework.authtoken.models import Token
from .serializers import RegisterSerializer, LoginSerializer, MeSerializer, TokenResponseSerializer
from drf_spectacular.utils import extend_schema, OpenApiResponse, extend_schema_view, OpenApiTypes

@extend_schema_view(
    post=extend_schema(summary="Create new account", tags=["Authentication"])
)
class Register(CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]



@extend_schema_view(
    post=extend_schema(summary="Login to existing account", tags=["Authentication"])
)
class Login(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        request=LoginSerializer,
        responses={
            200: TokenResponseSerializer,
            400: OpenApiResponse(description="invalid credentials"),
        }
    )
    def post(self, request):
        serializer = LoginSerializer(data=request.data, context={"request": request})
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data["user"]
        token, created = Token.objects.get_or_create(user=user)
        return Response({"token": token.key}, status=status.HTTP_200_OK)



@extend_schema_view(
    post=extend_schema(summary="Log out from account", tags=["Authentication"])
)
class Logout(APIView):
    @extend_schema(
        request=OpenApiTypes.NONE,
        responses={204: None}
    )
    def post(self, request):
        Token.objects.filter(user=request.user).delete()
        return Response(status=status.HTTP_204_NO_CONTENT)



@extend_schema_view(
    get=extend_schema(summary="See you account", tags=["Authentication"])
)
class Me(RetrieveAPIView):
    serializer_class = MeSerializer

    def get_object(self):
        return self.request.user