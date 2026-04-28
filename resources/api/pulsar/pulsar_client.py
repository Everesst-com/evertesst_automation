from pulsar import Client, AuthenticationTLS

def auth() -> Client:
    auth = AuthenticationTLS("\resources\api\pulsar\my-role.cert.pem", "\resources\api\pulsar\my-role.key-pk8.pem")
    return Client("pulsar+ssl://pulsar-tst02-sni.everesst.cegeka.com:443",
        tls_trust_certs_file_path="\resources\api\pulsar\ca.cert.pem",
        tls_allow_insecure_connection=False,
        authentication=auth)


def pulsar_wage_calculation_events_reader():
    pulsar_client = auth()
    
    consumer = pulsar_client.subscribe("WageCalculationCalculatedPublicEvent", subscription_name="wage_calculation_events_subscription")
    while True:
        msg = consumer.receive()
        try: 
            print(f"Received message: {msg.data().decode('utf-8')}")
            
        except Exception:
        # Message failed to be processed
            consumer.negative_acknowledge(msg)
    
    pulsar_client.close()

