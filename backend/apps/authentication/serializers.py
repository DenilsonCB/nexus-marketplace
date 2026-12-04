from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = User
        # TODO(security): En producción, remover is_merchant/is_customer de la entrada pública
        # y mover la activación de vendedor a un flujo separado de onboarding/KYC.
        fields = ('id', 'email', 'username', 'password', 'is_merchant', 'is_customer')
        extra_kwargs = {
            'password': {
                'write_only': True,
                'min_length': 8
            }
        }

    def create(self, validated_data):
        user = User.objects.create_user(
            email=validated_data['email'],
            username=validated_data['username'],
            password=validated_data['password'],
            is_merchant=validated_data.get('is_merchant', False),
            is_customer=validated_data.get('is_customer', True)
        )
        return user
